# -*- coding: utf-8 -*-
"""抖音视频流水线 · Phase 8 BGM 配乐：为每条成片匹配背景音乐（SenseAudio BGM skill），
并把配音与 BGM 混音（BGM 音量压低，不掩盖人声），输出 final 视频。

依赖：SenseAudio API（SENSEAUDIO_API_KEY）、curl、jq、ffmpeg
输入：<root>/voiceovers.json（含 totalDuration）+ <root>/render/{n}.mp4（Phase 7 静音成片）
输出：<root>/final/{n}.mp4（配音+BGM）+ <root>/bgm/{n}.mp3 + <root>/final.json

运行：python bgm.py --root .  [--bgm-gain 0.18]
降级：无 SENSEAUDIO_API_KEY → 仅把配音 mux 进成片（无 BGM）；BGM 生成失败 → 同上；
     配音缺失 → 直接复制静音成片。
"""
import os, sys, json, subprocess, time, argparse, shutil

BGM_TYPES = ["image", "video"]  # 仅标注用


def _load_dotenv(path):
    if not os.path.exists(path):
        return
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def _dur(path):
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            capture_output=True, text=True, timeout=30)
        return float(out.stdout.strip() or 0)
    except Exception:
        return 0.0


def _senseaudio_style(item, duration):
    """根据产品/主题构造 BGM 风格串。"""
    brand = item.get("brand", "掌工厂")
    topic = item.get("topic", "")
    # 工厂/提效/商务 → 现代、干净、有推动力
    base = "corporate, modern, clean, focused, light electronic, uplifting"
    if duration <= 30:
        dur_hint = "30-second loop, complete in 30 seconds"
    elif duration <= 90:
        dur_hint = "complete piece, build up in first third, peak in middle, resolve at end"
    else:
        dur_hint = "extended piece with intro, development, and outro"
    return f"{base}, {dur_hint}"


def _gen_bgm(style, key):
    """调用 SenseAudio 生成 BGM，返回音频 URL（取 version A）。"""
    create = subprocess.run(
        ["curl", "-s", "-X", "POST", "https://api.senseaudio.cn/v1/song/music/create",
         "-H", f"Authorization: Bearer {key}", "-H", "Content-Type: application/json",
         "-d", json.dumps({"model": "sensesong", "instrumental": True,
                           "style": style, "negative_tags": "vocals, lyrics, singing, spoken word"})],
        capture_output=True, text=True, timeout=30)
    try:
        tid = json.loads(create.stdout).get("task_id")
    except Exception:
        return None
    if not tid:
        return None
    # 轮询
    for _ in range(40):
        time.sleep(5)
        poll = subprocess.run(
            ["curl", "-s", f"https://api.senseaudio.cn/v1/song/music/pending/{tid}",
             "-H", f"Authorization: Bearer {key}"],
            capture_output=True, text=True, timeout=30)
        try:
            j = json.loads(poll.stdout)
        except Exception:
            continue
        if j.get("status") == "SUCCESS":
            return j.get("audio_url") or j.get("url")
        if j.get("status") == "FAILED":
            return None
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--bgm-gain", type=float, default=0.18, help="BGM 相对音量（默认0.18）")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    _load_dotenv(os.path.join(root, ".env"))

    voices = json.load(open(os.path.join(root, "voiceovers.json"), encoding="utf-8")) if os.path.exists(
        os.path.join(root, "voiceovers.json")) else []
    render_dir = os.path.join(root, "render")
    final_dir = os.path.join(root, "final")
    bgm_dir = os.path.join(root, "bgm")
    os.makedirs(final_dir, exist_ok=True)
    os.makedirs(bgm_dir, exist_ok=True)

    key = os.environ.get("SENSEAUDIO_API_KEY")
    if not key:
        print("[bgm] 未配置 SENSEAUDIO_API_KEY → 降级：不加 BGM，仅 mux 配音")

    manifest = []
    for item in voices:
        n = item.get("n")
        nn = str(n).zfill(2)
        silent_v = os.path.join(render_dir, f"zgc-{nn}.mp4")
        if not os.path.exists(silent_v):
            print(f"[bgm] n{nn} 缺少静音成片 {silent_v}，跳过")
            continue
        voice = item.get("mergedAudio")
        final = os.path.join(final_dir, f"zgc-{nn}.mp4")
        bgm_url = None
        bgm_path = None
        if key and voice and os.path.exists(voice):
            style = _senseaudio_style(item, item.get("totalDuration", 60))
            print(f"[bgm] n{nn} 生成 BGM: {style[:60]}...")
            bgm_url = _gen_bgm(style, key)
            if bgm_url:
                bgm_path = os.path.join(bgm_dir, f"zgc-{nn}.mp3")
                try:
                    subprocess.run(["curl", "-sL", "-o", bgm_path, bgm_url], check=True, timeout=60)
                except Exception as e:
                    print(f"    BGM 下载失败: {e}")
                    bgm_path = None
        # 混音
        if voice and os.path.exists(voice) and bgm_path and os.path.exists(bgm_path):
            subprocess.run([
                "ffmpeg", "-y", "-i", silent_v, "-i", voice, "-i", bgm_path,
                "-filter_complex",
                f"[1:a]volume=1.0[a];[2:a]volume={args.bgm_gain}[b];"
                f"[a][b]amix=inputs=2:dropout_transition=0[outa]",
                "-map", "0:v:0", "-map", "[outa]", "-c:v", "copy",
                "-c:a", "aac", "-shortest", final],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
            print(f"    -> 配音+BGM 混音完成")
        elif voice and os.path.exists(voice):
            subprocess.run([
                "ffmpeg", "-y", "-i", silent_v, "-i", voice,
                "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", final],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
            print(f"    -> 仅配音（无BGM）")
        else:
            shutil.copy(silent_v, final)
            print(f"    -> 无配音，复制静音成片")
        dur = _dur(final)
        manifest.append({"n": n, "video": final, "bgm": bgm_path, "duration": round(dur, 2),
                         "status": "ok"})
        print(f"  WROTE {final} ({dur:.1f}s)")

    out = os.path.join(root, "final.json")
    json.dump(manifest, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"\nWROTE {out}")


if __name__ == "__main__":
    main()
