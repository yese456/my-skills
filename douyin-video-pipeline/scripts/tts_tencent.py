# -*- coding: utf-8 -*-
"""抖音视频流水线 · Phase 6 配音生成：把每条口播脚本逐段生成配音，
按情感基调匹配语音风格（钩子=活泼吸引 / 痛点=温和关切 / 卖点=自信 / 行动=温暖），
分段拼接为完整配音，并输出带时间线的 voiceovers.json 供 Phase 7 精确对齐字幕。

依赖：tencentcloud-sdk-python-tts（已装入托管 Python venv）
凭证：.env 的 TENCENT_SECRET_ID / TENCENT_SECRET_KEY
输入：<root>/scripts.json
输出：<root>/voice/{n}.mp3（完整配音）+ <root>/voice/{n}_{tag}.mp3（分段）+ <root>/voiceovers.json

运行：python tts_tencent.py --root .
降级：某段 TTS 失败重试 2 次仍失败 → 该段用静音占位（时长按字数估算），整片仍可生成；
      整视频 TTS 全部失败 → status="silent"，Phase 7 退化为按 durationSec 计时。
"""
import os, sys, json, subprocess, time, argparse, re

# 情感基调 → 腾讯云 VoiceType（长文本语音合成）
VOICE_MAP = {
    "钩子": 1007,   # 欢馨女声（活泼、吸引）
    "痛点": 1010,   # 舒雅女声（温和、关切）
    "卖点": 1004,   # 情感男声（自信、专业）
    "行动": 1007,   # 欢馨女声（温暖、引导）
    "总结": 1003,   # 情感女声
}
DEFAULT_VOICE = 1003


def _load_dotenv(path):
    if not os.path.exists(path):
        return
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def _strip_mark(text):
    """去 **关键词** 标记，TTS 不需要加粗。"""
    return re.sub(r"\*\*([^*]+)\*\*", r"\1", text or "").strip()


def _dur(path):
    if not os.path.exists(path):
        return 0.0
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            capture_output=True, text=True, timeout=30)
        return float(out.stdout.strip() or 0)
    except Exception:
        return 0.0


def _silence(path, seconds=0.25):
    subprocess.run(
        ["ffmpeg", "-y", "-f", "lavfi", "-i", f"aevalsrc=0:d={seconds}",
         "-ar", "16000", "-ac", "1", "-c:a", "libmp3lame", path],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)


def _make_client():
    SID = os.environ.get("TENCENT_SECRET_ID")
    SKEY = os.environ.get("TENCENT_SECRET_KEY")
    if not SID or not SKEY:
        raise RuntimeError("缺少 TENCENT_SECRET_ID / TENCENT_SECRET_KEY")
    from tencentcloud.common import credential
    from tencentcloud.common.profile.client_profile import ClientProfile
    from tencentcloud.common.profile.http_profile import HttpProfile
    from tencentcloud.tts.v20190823 import tts_client
    cred = credential.Credential(SID, SKEY)
    hp = HttpProfile(); hp.endpoint = "tts.tencentcloudapi.com"
    cp = ClientProfile(); cp.httpProfile = hp
    return tts_client.TtsClient(cred, "", cp)


def _tts_one(client, text, voice_type):
    """长文本语音合成：CreateTtsTask → 轮询 DescribeTtsTaskStatus → 返回音频 URL。"""
    from tencentcloud.tts.v20190823 import models
    req = models.CreateTtsTaskRequest()
    req.from_json_string(json.dumps({
        "Text": text,
        "VoiceType": voice_type,
        "Codec": "mp3",
        "SampleRate": 16000,
        "Volume": 5,
        "Speed": 1.0,
        "ProjectId": 0,
    }))
    task_id = client.CreateTtsTask(req).Data.TaskId
    for _ in range(60):
        time.sleep(3)
        r2 = models.DescribeTtsTaskStatusRequest()
        r2.from_json_string(json.dumps({"TaskId": task_id}))
        s = client.DescribeTtsTaskStatus(r2)
        st = s.Data.Status  # 1进行中 2完成 3失败
        if st == 2:
            return s.Data.ResultUrl or s.Data.Url
        if st == 3:
            raise RuntimeError("TTS失败: " + str(getattr(s.Data, "ErrorMsg", "")))
    raise TimeoutError("TTS轮询超时")


def _download(url, path):
    subprocess.run(["curl", "-sL", "-o", path, url], check=True, timeout=60)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--gap", type=float, default=0.25, help="段间静音秒数")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    _load_dotenv(os.path.join(root, ".env"))

    sp = os.path.join(root, "scripts.json")
    if not os.path.exists(sp):
        print("缺少 scripts.json：请先完成 Phase 4"); sys.exit(2)
    scripts = json.load(open(sp, encoding="utf-8"))

    VOICE_DIR = os.path.join(root, "voice")
    os.makedirs(VOICE_DIR, exist_ok=True)
    silence_f = os.path.join(VOICE_DIR, "_silence.mp3")
    _silence(silence_f, args.gap)

    client = _make_client()
    manifest = []
    for item in scripts:
        n = item.get("n")
        nn = str(n).zfill(2)
        print(f"\n[tts] n{nn} @{(item.get('author',''))}", flush=True)
        sections = item.get("sections", [])
        segs = []
        ok_count = 0
        for sec in sections:
            tag = sec.get("tag", "")
            text = _strip_mark(sec.get("text", ""))
            voice = VOICE_MAP.get(tag, DEFAULT_VOICE)
            seg_path = os.path.join(VOICE_DIR, f"{nn}_{tag}.mp3")
            audio_url = None
            for attempt in range(3):
                try:
                    audio_url = _tts_one(client, text, voice)
                    break
                except Exception as e:
                    print(f"    [{tag}] 尝试{attempt+1}失败: {e}")
                    time.sleep(2)
            if audio_url:
                try:
                    _download(audio_url, seg_path)
                except Exception as e:
                    print(f"    [{tag}] 下载失败: {e}")
                    audio_url = None
            if audio_url and os.path.exists(seg_path) and os.path.getsize(seg_path) > 1000:
                d = _dur(seg_path)
                segs.append({"tag": tag, "text": text, "audio": seg_path,
                             "voiceType": voice, "duration": d})
                ok_count += 1
                print(f"    [{tag}] OK {d:.1f}s voice={voice}")
            else:
                # 降级：用静音占位（时长按字数估算 4.5 字/秒），保证时间线连续
                est = max(1.0, len(text) / 4.5)
                ph = os.path.join(VOICE_DIR, f"{nn}_{tag}_ph.mp3")
                _silence(ph, est)
                segs.append({"tag": tag, "text": text, "audio": ph,
                             "voiceType": voice, "duration": est, "degraded": True})
                print(f"    [{tag}] 降级静音占位 {est:.1f}s")

        # 拼接：seg + silence + seg + ...
        total = 0.0
        timeline = []
        concat_list = []
        for i, s in enumerate(segs):
            concat_list.append(s["audio"])
            timeline.append({"tag": s["tag"], "text": s["text"],
                             "voiceType": s["voiceType"],
                             "start": round(total, 2),
                             "end": round(total + s["duration"], 2),
                             "degraded": s.get("degraded", False)})
            total += s["duration"]
            if i < len(segs) - 1:
                concat_list.append(silence_f)
                total += args.gap
        merged = os.path.join(VOICE_DIR, f"{nn}.mp3")
        if concat_list:
            lst = os.path.join(VOICE_DIR, f"{nn}_list.txt")
            with open(lst, "w", encoding="utf-8") as f:
                for c in concat_list:
                    f.write(f"file '{os.path.abspath(c).replace(chr(92), '/')}'\n")
            subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0",
                            "-i", lst, "-c:a", "libmp3lame", "-ar", "16000",
                            "-ac", "1", merged],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
        status = "ok" if ok_count == len(segs) else ("partial" if ok_count > 0 else "silent")
        manifest.append({
            "n": n, "videoId": item.get("videoId"),
            "mergedAudio": merged if os.path.exists(merged) else None,
            "totalDuration": round(total, 2),
            "segments": timeline,
            "status": status,
            "fallbackDurationSec": item.get("durationSec"),
        })
        print(f"  -> 配音 {merged} 总时长 {total:.1f}s status={status}")

    out = os.path.join(root, "voiceovers.json")
    json.dump(manifest, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"\nWROTE {out}")


if __name__ == "__main__":
    main()
