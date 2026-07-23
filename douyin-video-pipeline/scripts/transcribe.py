# -*- coding: utf-8 -*-
"""抖音视频流水线 · Phase 3 转写：下载视频 -> ffmpeg 抽音频 -> 腾讯云 ASR。

依赖：tencentcloud-sdk-python-asr（用 setup_check.py --install-deps 装到当前 Python）
凭证：工作目录 .env 的 TENCENT_SECRET_ID / TENCENT_SECRET_KEY（脚本自动读取）
输入：<root>/selected.json（用户选定的视频清单，含 vid/author/topic/share_url）
输出：<root>/transcripts/{id}.txt + <root>/transcripts.md（按 topic 分组汇总）

运行：python transcribe.py --root .   （--root 默认当前目录）
"""
import os, sys, json, base64, subprocess, time, argparse

def _load_dotenv(path):
    if not os.path.exists(path):
        return
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    _load_dotenv(os.path.join(root, ".env"))

    sel_path = os.path.join(root, "selected.json")
    if not os.path.exists(sel_path):
        print("缺少 selected.json：请先完成 Phase 2 并确认下载范围"); sys.exit(2)
    videos = json.load(open(sel_path, encoding="utf-8"))

    AUDIO = os.path.join(root, "audio")
    TXT = os.path.join(root, "transcripts")
    os.makedirs(AUDIO, exist_ok=True)
    os.makedirs(TXT, exist_ok=True)

    SID = os.environ.get("TENCENT_SECRET_ID")
    SKEY = os.environ.get("TENCENT_SECRET_KEY")
    if not SID or not SKEY:
        print("缺少 TENCENT_SECRET_ID / TENCENT_SECRET_KEY（写入 .env 后重试）"); sys.exit(2)

    from tencentcloud.common import credential
    from tencentcloud.common.profile.client_profile import ClientProfile
    from tencentcloud.common.profile.http_profile import HttpProfile
    from tencentcloud.asr.v20190614 import asr_client, models
    cred = credential.Credential(SID, SKEY)
    hp = HttpProfile(); hp.endpoint = "asr.tencentcloudapi.com"
    cp = ClientProfile(); cp.httpProfile = hp
    client = asr_client.AsrClient(cred, "", cp)

    UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15"

    # 真实 CDN 播放地址映射（来自搜索结果，优先于直链）
    url_map = {}
    cons_path = os.path.join(root, "videos_consolidated.json")
    if os.path.exists(cons_path):
        for v in json.load(open(cons_path, encoding="utf-8")):
            if v.get("video_url"):
                url_map[str(v.get("id") or v.get("vid"))] = v["video_url"]

    def download(v):
        vid = str(v.get("vid") or v.get("id"))
        mp4 = os.path.join(AUDIO, vid + ".mp4")
        if os.path.exists(mp4) and os.path.getsize(mp4) >= 5000:
            return mp4
        url = v.get("video_url") or v.get("download_url") or url_map.get(vid)
        tried = []
        if url:
            tried.append(url)
        tried.append(f"https://aweme.snssdk.com/aweme/v1/play/?video_id={vid}&ratio=720p&line=0")
        for u in tried:
            try:
                subprocess.run(["curl", "-sL", "-A", UA, "-o", mp4, u], check=True, timeout=90)
            except Exception:
                pass
            if os.path.exists(mp4) and os.path.getsize(mp4) >= 5000:
                return mp4
        raise RuntimeError(f"下载失败 vid={vid}")

    def to_mp3(mp4, vid, bitrate="64k"):
        mp3 = os.path.join(AUDIO, vid + ".mp3")
        if not os.path.exists(mp3) or os.path.getsize(mp3) < 500:
            subprocess.run(["ffmpeg", "-y", "-i", mp4, "-ac", "1", "-ar", "16000",
                            "-b:a", bitrate, mp3], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return mp3

    def asr(mp3, vid, mp4):
        txt = os.path.join(TXT, vid + ".txt")
        if os.path.exists(txt) and os.path.getsize(txt) > 0:
            return open(txt, encoding="utf-8").read()
        data = base64.b64encode(open(mp3, "rb").read()).decode()
        if len(data) > 5 * 1024 * 1024:  # 录音文件识别 Data 上限 5MB
            mp3_32 = os.path.join(AUDIO, vid + "_32k.mp3")
            subprocess.run(["ffmpeg", "-y", "-i", mp4, "-ac", "1", "-ar", "16000",
                            "-b:a", "32k", mp3_32], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            data = base64.b64encode(open(mp3_32, "rb").read()).decode()
        req = models.CreateRecTaskRequest()
        req.from_json_string(json.dumps({
            "EngineModelType": "16k_zh", "ChannelNum": 1, "ResTextFormat": 0,
            "SourceType": 1, "DataType": 1, "Data": data
        }))
        task_id = client.CreateRecTask(req).Data.TaskId
        for _ in range(100):
            time.sleep(3)
            r2 = models.DescribeTaskStatusRequest()
            r2.from_json_string(json.dumps({"TaskId": task_id}))
            s = client.DescribeTaskStatus(r2)
            st = s.Data.Status  # 0等待 1识别中 2完成 3失败
            if st == 2:
                text = s.Data.Result or ""
                open(txt, "w", encoding="utf-8").write(text)
                return text
            if st == 3:
                raise RuntimeError("ASR失败: " + str(getattr(s.Data, "ErrorMsg", "")))
        raise TimeoutError("ASR轮询超时 " + vid)

    results = []
    for v in videos:
        vid = v.get("vid") or v.get("id")
        print("==>", v.get("author", ""), vid, flush=True)
        try:
            mp4 = download(v)
            mp3 = to_mp3(mp4, vid)
            text = asr(mp3, vid, mp4)
            results.append({**v, "text": text})
            print("   OK len=%d" % len(text), flush=True)
        except Exception as e:
            import traceback; traceback.print_exc()
            results.append({**v, "text": f"[ERROR] {e}"})

    # 汇总
    out = os.path.join(root, "transcripts.md")
    topic_order, by_topic = [], {}
    for r in results:
        t = r.get("topic", "未分类")
        by_topic.setdefault(t, []).append(r)
        if t not in topic_order:
            topic_order.append(t)
    with open(out, "w", encoding="utf-8") as f:
        f.write("# 视频转写文案（腾讯云 ASR · 16k_zh）\n\n")
        f.write("_数据来源：抖音视频下载后语音识别。_\n\n")
        for t in topic_order:
            f.write(f"## {t}\n\n")
            for r in by_topic[t]:
                f.write(f"### @{r.get('author','')}（视频ID {r.get('id','')}）\n")
                f.write(f"- 链接：{r.get('share_url', r.get('link',''))}\n")
                f.write(f"- 转写文案：\n\n{r['text']}\n\n---\n\n")
    print("WROTE", out)

if __name__ == "__main__":
    main()
