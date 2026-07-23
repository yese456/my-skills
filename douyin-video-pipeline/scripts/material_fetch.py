# -*- coding: utf-8 -*-
"""抖音视频流水线 · Phase 5 素材获取：根据口播脚本每段的关键词，调用 media-downloader
下载高匹配度素材（图片/视频），输出 assets.json 供 Phase 7 使用。

设计要点（高精度匹配）：
- 关键词由 Phase 4 在写脚本时按段给出 `keywords`（英文，1-2 个具体视觉词），
  直接用于图库检索（Pexels/Pixabay 对英文匹配更准）。
- 检索失败按「精确组合词 → 单一词 → 更宽同义词」三级重试，仍失败则标记 fallback，
  由 Remotion 用品牌占位卡兜底（不影响成片生成）。

依赖：media-downloader 技能（同级别目录下的 media_cli.py）、requests、图库 API Key。
输入：<root>/scripts.json（每段含 keywords）  +  <root>/assets/ 输出目录
输出：<root>/assets.json

运行：python material_fetch.py --root .  [--per-section 2] [--no-video]
"""
import os, sys, json, subprocess, shutil, argparse, re

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# media-downloader 与本技能同级，定位其 media_cli.py
MEDIA_CLI = os.path.join(os.path.dirname(SKILL_DIR), "media-downloader", "media_cli.py")
if not os.path.exists(MEDIA_CLI):
    MEDIA_CLI = os.environ.get("MEDIA_CLI", "")


def _load_dotenv(path):
    if not os.path.exists(path):
        return
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def _clean_kw(kw):
    """清洗关键词：只留英文/数字/空格，转小写，方便图库检索。"""
    kw = re.sub(r"[^\x00-\x7F]+", " ", str(kw))  # 去中文
    kw = re.sub(r"\s+", " ", kw).strip().lower()
    return kw


def _run_media_cli(query, kind, out_dir, count):
    """调用 media_cli.py 下载。返回下载成功的文件列表。"""
    if not MEDIA_CLI or not os.path.exists(MEDIA_CLI):
        print("  [WARN] 未找到 media_cli.py，跳过素材下载")
        return []
    cmd = [sys.executable, MEDIA_CLI, kind, query, "-n", str(count), "-o", out_dir]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    except Exception as e:
        print("  [ERR] media_cli 调用失败:", e)
        return []
    # 统计实际落盘文件
    got = []
    if os.path.isdir(out_dir):
        for f in os.listdir(out_dir):
            if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".mp4")):
                p = os.path.join(out_dir, f)
                if os.path.getsize(p) > 2000:
                    got.append(p)
    return got


def fetch_for_section(section, out_dir, per_section, allow_video):
    """为一段下载素材，三级重试。返回 (assets, status)。"""
    kws = section.get("keywords") or []
    # 构造检索词队列：精确组合 → 单关键词 → 宽同义词
    queue = []
    cleaned = [_clean_kw(k) for k in kws if _clean_kw(k)]
    if cleaned:
        queue.append(" ".join(cleaned))          # 精确组合
        queue.extend(cleaned)                     # 单个词
    queue.append("factory manufacturing")         # 宽兜底（保证有工业素材）

    tried = set()
    for q in queue:
        if not q or q in tried:
            continue
        tried.add(q)
        got = _run_media_cli(q, "image", out_dir, per_section)
        if got:
            return got, "ok"
        # 图片失败，尝试视频素材
        if allow_video:
            vgot = _run_media_cli(q, "video", out_dir, 1)
            if vgot:
                return vgot, "ok"
    return [], "fallback"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--per-section", type=int, default=2)
    ap.add_argument("--no-video", action="store_true", help="不下载视频素材，只下图片")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    _load_dotenv(os.path.join(root, ".env"))

    sp = os.path.join(root, "scripts.json")
    if not os.path.exists(sp):
        print("缺少 scripts.json：请先完成 Phase 4"); sys.exit(2)
    scripts = json.load(open(sp, encoding="utf-8"))

    assets_root = os.path.join(root, "assets")
    os.makedirs(assets_root, exist_ok=True)

    manifest = []
    for item in scripts:
        n = item.get("n")
        nn = str(n).zfill(2)
        sec_assets = []
        for si, sec in enumerate(item.get("sections", []), 1):
            out_dir = os.path.join(assets_root, f"n{nn}", f"s{si}")
            os.makedirs(out_dir, exist_ok=True)
            got, status = fetch_for_section(sec, out_dir, args.per_section, not args.no_video)
            sec_assets.append({
                "tag": sec.get("tag", ""),
                "keywords": sec.get("keywords", []),
                "assets": got,
                "status": status,
            })
            print(f"[material] n{nn} s{si} {sec.get('tag','')} -> {len(got)} 个素材 ({status})")
        manifest.append({
            "n": n,
            "videoId": item.get("videoId"),
            "author": item.get("author", ""),
            "topic": item.get("topic", ""),
            "sections": sec_assets,
        })

    out = os.path.join(root, "assets.json")
    json.dump(manifest, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    ok = sum(1 for m in manifest for s in m["sections"] if s["status"] == "ok")
    fb = sum(1 for m in manifest for s in m["sections"] if s["status"] == "fallback")
    print(f"\nWROTE {out}  素材段 ok={ok} fallback={fb}")


if __name__ == "__main__":
    main()
