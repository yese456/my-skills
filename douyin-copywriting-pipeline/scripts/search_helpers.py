# -*- coding: utf-8 -*-
"""抖音视频流水线 · Phase 2 解析 Agentkey(TikHub) 原始搜索结果。

输入：--indir 目录下所有 *.json（每次关键词搜索的原始返回）
输出：
  <outdir>/videos_consolidated.json  去重后的视频清单
  <outdir>/report.md                 带链接/互动数据的可读报表

运行：python search_helpers.py --indir raw_search --outdir .
"""
import os, sys, json, glob, argparse

def _dig(o, *keys, default=None):
    for k in keys:
        if not isinstance(o, dict):
            return default
        o = o.get(k, default)
        if o is None:
            return default
    return o

def _extract_awemes(raw, source_tag):
    """从单个 Agentkey 响应里抽出 aweme_info 列表，兼容多种结构。"""
    out = []
    # 常见结构: data.data.business_data[i].data.aweme_info
    bd = _dig(raw, "data", "data", "business_data")
    if bd is None:
        bd = _dig(raw, "data", "data", "aweme_list")
    if bd is None:
        bd = _dig(raw, "data", "business_data")
    if bd is None:
        bd = _dig(raw, "data", "aweme_list")
    if bd is None:
        bd = _dig(raw, "data", "data", "data", "aweme_list")
    if isinstance(bd, dict):
        bd = [bd]
    if not isinstance(bd, list):
        return out
    for item in bd:
        aweme = _dig(item, "data", "aweme_info")
        if aweme is None and isinstance(item, dict) and "aweme_info" in item:
            aweme = item["aweme_info"]
        if aweme is None and isinstance(item, dict) and "aweme_id" in item:
            aweme = item
        if not aweme:
            continue
        out.append(aweme)
    return out

def _play_url(a):
    """抽取可下载地址。优先用 video.play_addr.uri 构造 aweme 播放接口，避免 CDN URL 过期/403。"""
    video = a.get("video") or {}
    # 优先取低码率 bit_rate 的 uri，下载更稳定、ASR 足够用
    brs = video.get("bit_rate") or []
    if isinstance(brs, list):
        for br in sorted(brs, key=lambda x: x.get("bit_rate", 10**12) if isinstance(x, dict) else 10**12):
            pa = (br or {}).get("play_addr") or {}
            uri = pa.get("uri")
            if uri:
                return f"https://aweme.snssdk.com/aweme/v1/play/?video_id={uri}&ratio=720p&line=0"
            urls = pa.get("url_list") or []
            for u in urls:
                if "aweme/v1/play" in u or "api-play" in u or "api.amemv" in u:
                    return u
    for key in ("play_addr", "play_addr_h264", "download_addr"):
        pa = video.get(key) or {}
        uri = pa.get("uri")
        if uri:
            return f"https://aweme.snssdk.com/aweme/v1/play/?video_id={uri}&ratio=720p&line=0"
        urls = pa.get("url_list") or []
        for u in urls:
            if "aweme/v1/play" in u or "api-play" in u or "api.amemv" in u:
                return u
        if urls:
            return urls[0]
    return ""

def _parse_aweme(a, source_tag):
    aid = str(a.get("aweme_id") or _dig(a, "statistics", "aweme_id") or "")
    if not aid:
        return None
    author = a.get("author", {}) or {}
    nick = author.get("nickname", "") or author.get("unique_id", "") or "未知作者"
    uid = author.get("unique_id", "") or ""
    author_label = nick + (f"(@{uid})" if uid else "")
    stat = a.get("statistics", {}) or {}
    def num(k):
        v = stat.get(k, 0) or 0
        try:
            return int(v)
        except Exception:
            return 0
    return {
        "id": aid,
        "vid": aid,  # 下载用 video_id（直链失效时的兜底）
        "video_url": _play_url(a),  # 真实 CDN 播放地址（优先用于下载）
        "cover": _dig(a, "video", "cover", "url_list", default=[""]),
        "author": author_label,
        "desc": (a.get("desc") or "").strip(),
        "topic": source_tag,
        "digg": num("digg_count"),
        "comment": num("comment_count"),
        "share": num("share_count"),
        "collect": num("collect_count"),
        "create_time": a.get("create_time", ""),
        "is_top": a.get("is_top", False),
        "share_url": f"https://www.iesdouyin.com/share/video/{aid}/",
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--indir", required=True)
    ap.add_argument("--outdir", default=".")
    args = ap.parse_args()

    files = sorted(glob.glob(os.path.join(args.indir, "*.json")))
    if not files:
        print("未找到原始搜索结果:", args.indir); sys.exit(2)

    seen = {}
    for fp in files:
        tag = os.path.splitext(os.path.basename(fp))[0]
        try:
            raw = json.load(open(fp, encoding="utf-8"))
        except Exception as e:
            print("跳过无法解析的文件", fp, e); continue
        for aw in _extract_awemes(raw, tag):
            rec = _parse_aweme(aw, tag)
            if not rec:
                continue
            if rec["id"] not in seen:
                seen[rec["id"]] = rec

    videos = sorted(seen.values(), key=lambda r: r["digg"], reverse=True)
    os.makedirs(args.outdir, exist_ok=True)
    out_json = os.path.join(args.outdir, "videos_consolidated.json")
    json.dump(videos, open(out_json, "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)

    # 报表：字段顺序固定为 话题、创作者、点赞、收藏、评论、视频链接，方便用户快速筛选。
    lines = ["# 抖音热门视频搜索报表", "",
             f"_共检索到 **{len(videos)}** 条去重视频（来自 {len(files)} 次关键词搜索）_", "",
             "| # | 话题 | 创作者 | 点赞 | 收藏 | 评论 | 视频链接 |",
             "|---|------|--------|-----:|-----:|-----:|----------|"]
    for i, v in enumerate(videos, 1):
        lines.append(
            f"| {i} | {v['topic']} | {v['author']} | {v['digg']} | "
            f"{v['collect']} | {v['comment']} | [打开]({v['share_url']}) |")
    lines += ["", "---", "",
              "下一步：让用户确认下载全部或指定部分，生成 `selected.json`（保留 vid/author/link/topic）。"]
    report = os.path.join(args.outdir, "report.md")
    open(report, "w", encoding="utf-8").write("\n".join(lines))

    print(f"解析完成：{len(videos)} 条 -> {out_json}")
    print(f"报表 -> {report}")

if __name__ == "__main__":
    main()
