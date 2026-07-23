import {
  AbsoluteFill,
  useCurrentFrame,
  interpolate,
  useMemo,
} from "remotion";

const FONT =
  '"Microsoft YaHei","Microsoft YaHei UI","SimHei","Noto Sans SC",sans-serif';
const GOLD = "#FFD23F";
const CYAN = "#38E1FF";
const DEEP = "#0A1F44";
const PAIN = "#9FC3FF";
const MAX_PER_PAGE = 46; // 每页约 46 个中文字，竖屏可读

const tagColor = (tag) => {
  if (tag === "钩子" || tag === "行动") return GOLD;
  if (tag === "卖点") return CYAN;
  return PAIN;
};

// 渲染 **keyword** 为金色高亮（用于 On-screen 强调）
const Highlight = ({ text, color = GOLD }) => {
  const parts = text.split(/(\*\*[^*]+\*\*)/g);
  return (
    <>
      {parts.map((p, i) =>
        p.startsWith("**") && p.endsWith("**") ? (
          <span key={i} style={{ color, fontWeight: 800 }}>
            {p.slice(2, -2)}
          </span>
        ) : (
          <span key={i}>{p}</span>
        )
      )}
    </>
  );
};

const Background = () => (
  <AbsoluteFill
    style={{
      background: `radial-gradient(120% 80% at 50% -10%, #16386e 0%, ${DEEP} 55%, #061634 100%)`,
    }}
  >
    <AbsoluteFill
      style={{
        backgroundImage:
          "linear-gradient(rgba(56,225,255,0.06) 1px, transparent 1px), linear-gradient(90deg, rgba(56,225,255,0.06) 1px, transparent 1px)",
        backgroundSize: "90px 90px",
        opacity: 0.7,
      }}
    />
  </AbsoluteFill>
);

const TopBar = ({ brand, topic, author }) => (
  <AbsoluteFill
    style={{ height: 120, alignItems: "center", justifyContent: "space-between",
      flexDirection: "row", padding: "0 64px", paddingTop: 56 }}
  >
    <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 46, color: "#fff",
      letterSpacing: 2, display: "flex", alignItems: "center", gap: 14 }}>
      <span style={{ width: 18, height: 18, borderRadius: 5, background: GOLD, display: "inline-block" }} />
      {brand}
    </div>
    <div style={{ fontFamily: FONT, fontSize: 24, color: CYAN, border: `1.5px solid ${CYAN}`,
      borderRadius: 999, padding: "8px 20px", background: "rgba(56,225,255,0.08)" }}>
      {topic}
    </div>
    <div style={{ position: "absolute", top: 120, right: 64, fontFamily: FONT,
      fontSize: 20, color: "rgba(255,255,255,0.45)" }}>
      基于 @{author} 视频改写
    </div>
  </AbsoluteFill>
);

const LabelChip = ({ label, color }) => (
  <div style={{ fontFamily: FONT, fontSize: 26, fontWeight: 800, color,
    border: `1.5px solid ${color}`, borderRadius: 8, padding: "6px 18px",
    marginBottom: 28, alignSelf: "flex-start", background: "rgba(255,255,255,0.04)" }}>
    {label}
  </div>
);

// 把各 section 拆成可分页的句子块
function buildPages(sections) {
  const pages = [];
  const splitSent = (s) => s.split(/(?<=[。！？\n])/).map((x) => x.trim()).filter(Boolean);
  for (const sec of sections || []) {
    const color = tagColor(sec.tag);
    let buf = "";
    const flush = () => { if (buf) { pages.push({ tag: sec.tag, color, text: buf }); buf = ""; } };
    for (const sent of splitSent(sec.text || "")) {
      if (!sent) continue;
      if (buf.length + sent.length <= MAX_PER_PAGE) {
        buf += sent;
      } else {
        flush();
        if (sent.length > MAX_PER_PAGE) {
          for (let i = 0; i < sent.length; i += MAX_PER_PAGE)
            pages.push({ tag: sec.tag, color, text: sent.slice(i, i + MAX_PER_PAGE) });
        } else {
          buf = sent;
        }
      }
    }
    flush();
  }
  return pages;
}

const LowerThird = ({ brand, tagline }) => (
  <AbsoluteFill
    style={{ height: 150, top: "auto", bottom: 18, alignItems: "center",
      justifyContent: "center", flexDirection: "column", gap: 10 }}
  >
    <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 34, color: GOLD }}>
      {brand} · 关注领行业落地模板
    </div>
    <div style={{ fontFamily: FONT, fontSize: 24, color: "rgba(255,255,255,0.7)", letterSpacing: 1 }}>
      {tagline}
    </div>
    <div style={{ position: "absolute", left: 0, bottom: -18, height: 8,
      width: "var(--p,0%)", background: `linear-gradient(90deg, ${CYAN}, ${GOLD})` }} />
  </AbsoluteFill>
);

const EndCard = ({ brand, tagline }) => (
  <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", flexDirection: "column", gap: 26,
    background: `radial-gradient(120% 80% at 50% 40%, #16386e 0%, ${DEEP} 70%)` }}>
    <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 130, color: "#fff", letterSpacing: 6 }}>{brand}</div>
    <div style={{ fontFamily: FONT, fontSize: 40, color: CYAN, letterSpacing: 2 }}>{tagline}</div>
    <div style={{ fontFamily: FONT, fontSize: 32, color: GOLD, fontWeight: 800 }}>关注获取行业落地模板</div>
  </AbsoluteFill>
);

export const ZhangGongChang = ({ item }) => {
  const frame = useCurrentFrame();
  const brand = item.brand || "掌工厂";
  const tagline = item.tagline || "数字化管理 · MES · 生产效率提升";
  const durationSec = item.durationSec || 60;
  const speechFrames = Math.round(durationSec * 30);
  const endFrames = 90;
  const totalFrames = speechFrames + endFrames;

  const pages = useMemo(() => buildPages(item.sections), [item]);
  const totalChars = pages.reduce((a, p) => a + p.text.length, 0) || 1;
  const alloc = pages.map((p) => Math.max(1, Math.round((speechFrames * p.text.length) / totalChars)));
  let acc = 0;
  const starts = alloc.map((f) => { const s = acc; acc += f; return s; });

  // 进度条（CSS 变量）
  const pct = Math.min(100, Math.round((frame / totalFrames) * 100));

  if (frame >= speechFrames) {
    return (
      <AbsoluteFill style={{ backgroundColor: DEEP, fontFamily: FONT }}>
        <Background />
        <EndCard brand={brand} tagline={tagline} />
      </AbsoluteFill>
    );
  }

  let idx = 0;
  for (let i = 0; i < pages.length; i++) {
    if (frame >= starts[i] && frame < starts[i] + alloc[i]) { idx = i; break; }
  }
  const p = pages[idx] || pages[0];
  const local = frame - starts[idx];
  const inT = Math.min(1, local / 10);
  const op = inT;
  const y = interpolate(inT, [0, 1], [36, 0]);

  return (
    <AbsoluteFill style={{ backgroundColor: DEEP, fontFamily: FONT }}>
      <Background />
      <TopBar brand={brand} topic={item.topic || ""} author={item.author || ""} />
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "flex-start", padding: "0 96px", paddingTop: 40 }}>
        <div style={{ opacity: op, transform: `translateY(${y}px)`, display: "flex", flexDirection: "column" }}>
          <LabelChip label={p.tag} color={p.color} />
          <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 52, lineHeight: 1.45,
            color: "#fff", textShadow: "0 4px 24px rgba(0,0,0,0.45)", maxWidth: 900 }}>
            <Highlight text={p.text} color={p.color} />
          </div>
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{ alignItems: "flex-end", justifyContent: "flex-end", padding: "0 64px 36px" }}>
        <div style={{ width: 200, height: 8, borderRadius: 4, overflow: "hidden",
          background: "rgba(255,255,255,0.12)" }}>
          <div style={{ width: `${pct}%`, height: "100%", background: `linear-gradient(90deg, ${CYAN}, ${GOLD})` }} />
        </div>
      </AbsoluteFill>
      <LowerThird brand={brand} tagline={tagline} />
    </AbsoluteFill>
  );
};
