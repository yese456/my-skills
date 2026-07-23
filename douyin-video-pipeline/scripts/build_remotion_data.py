# -*- coding: utf-8 -*-
"""抖音视频流水线 · Phase 7 准备：把 scripts.json + assets.json + voiceovers.json
合并为 Remotion 的 src/data.json，并把素材复制到 remotion/public/assets/（用 staticFile 引用）。

输入：<root>/scripts.json, assets.json, voiceovers.json
输出：<remotion>/src/data.json  +  <remotion>/public/assets/*.jpg|png|mp4

运行：python build_remotion_data.py --root . --remotion <skill>/scripts/remotion
"""
import os, sys, json, shutil, argparse

EXTS = (".jpg", ".jpeg", ".png", ".webp", ".mp4")


def _load(p):
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--remotion", required=True, help="remotion 项目目录")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    remotion = os.path.abspath(args.remotion)

    scripts = _load(os.path.join(root, "scripts.json")) or []
    assets = _load(os.path.join(root, "assets.json")) or []
    voices = _load(os.path.join(root, "voiceovers.json")) or []

    by_n_assets = {a["n"]: a for a in assets}
    by_n_voice = {v["n"]: v for v in voices}

    pub = os.path.join(remotion, "public", "assets")
    os.makedirs(pub, exist_ok=True)

    out = []
    for item in scripts:
        n = item.get("n")
        nn = str(n).zfill(2)
        a = by_n_assets.get(n, {})
        v = by_n_voice.get(n, {})
        sec_assets_list = [s.get("assets", []) for s in a.get("sections", [])]
        vsegs = v.get("segments", [])

        silent = v.get("status") == "silent" or not vsegs
        segments = []
        for si, sec in enumerate(item.get("sections", [])):
            asset_paths = sec_assets_list[si] if si < len(sec_assets_list) else []
            copied = []
            for ai, apath in enumerate(asset_paths):
                if os.path.exists(apath) and apath.lower().endswith(EXTS):
                    ext = os.path.splitext(apath)[1].lower()
                    name = f"n{nn}_s{si+1}_{ai+1}{ext}"
                    shutil.copy(apath, os.path.join(pub, name))
                    copied.append("assets/" + name)
            if silent:
                segments.append({
                    "tag": sec.get("tag", ""), "text": sec.get("text", ""),
                    "start": 0, "end": 0, "assets": copied,
                })
            else:
                vs = vsegs[si] if si < len(vsegs) else None
                if vs:
                    segments.append({
                        "tag": vs.get("tag", sec.get("tag", "")),
                        "text": vs.get("text", sec.get("text", "")),
                        "start": vs.get("start", 0), "end": vs.get("end", 0),
                        "assets": copied,
                    })
                else:
                    segments.append({
                        "tag": sec.get("tag", ""), "text": sec.get("text", ""),
                        "start": 0, "end": 0, "assets": copied,
                    })

        out.append({
            "n": n,
            "brand": item.get("brand", "掌工厂"),
            "tagline": item.get("tagline", "数字化管理 · MES · 生产效率提升"),
            "topic": item.get("topic", ""),
            "author": item.get("author", ""),
            "videoId": item.get("videoId"),
            "link": item.get("link", ""),
            "totalDuration": v.get("totalDuration") or item.get("durationSec") or 60,
            "silent": silent,
            "segments": segments,
            "sections": item.get("sections", []),  # 静音降级时用
        })

    data_json = os.path.join(remotion, "src", "data.json")
    json.dump(out, open(data_json, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"WROTE {data_json}  ({len(out)} 条, 素材目录 {pub})")


if __name__ == "__main__":
    main()
