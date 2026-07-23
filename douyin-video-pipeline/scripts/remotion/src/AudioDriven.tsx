import {
  AbsoluteFill,
  useCurrentFrame,
  useVideoConfig,
  interpolate,
  staticFile,
  Img,
} from "remotion";

const FONT =
  '"Microsoft YaHei","Microsoft YaHei UI","SimHei","Noto Sans SC",sans-serif';
const GOLD = "#FFD23F";
const CYAN = "#38E1FF";
const DEEP = "#0A1F44";
const PAIN = "#9FC3FF";

const tagColor = (tag) => {
  if (tag === "钩子" || tag === "行动") return GOLD;
  if (tag === "卖点") return CYAN;
  return PAIN;
};

const Highlight = ({ text, color = GOLD }) => {
  const parts = String(text).split(/(\*\*[^*]+\*\*)/g);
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
    style={{
      height: 120,
      alignItems: "center",
      justifyContent: "space-between",
      flexDirection: "row",
      padding: "0 64px",
      paddingTop: 56,
    }}
  >
    <div
      style={{
        fontFamily: FONT,
        fontWeight: 900,
        fontSize: 46,
        color: "#fff",
        letterSpacing: 2,
        display: "flex",
        alignItems: "center",
        gap: 14,
      }}
    >
      <span
        style={{
          width: 18,
          height: 18,
          borderRadius: 5,
          background: GOLD,
          display: "inline-block",
        }}
      />
      {brand}
    </div>
    <div
      style={{
        fontFamily: FONT,
        fontSize: 24,
        color: CYAN,
        border: `1.5px solid ${CYAN}`,
        borderRadius: 999,
        padding: "8px 20px",
        background: "rgba(56,225,255,0.08)",
      }}
    >
      {topic}
    </div>
    <div
      style={{
        position: "absolute",
        top: 120,
        right: 64,
        fontFamily: FONT,
        fontSize: 20,
        color: "rgba(255,255,255,0.45)",
      }}
    >
      基于 @{author} 视频改写
    </div>
  </AbsoluteFill>
);

const LabelChip = ({ label, color }) => (
  <div
    style={{
      fontFamily: FONT,
      fontSize: 26,
      fontWeight: 800,
      color,
      border: `1.5px solid ${color}`,
      borderRadius: 8,
      padding: "6px 18px",
      marginBottom: 28,
      alignSelf: "flex-start",
      background: "rgba(255,255,255,0.04)",
    }}
  >
    {label}
  </div>
);

// B-roll 占位卡（无素材时）
const PlaceholderCard = ({ keyword }) => (
  <AbsoluteFill
    style={{
      justifyContent: "center",
      alignItems: "center",
      background: `radial-gradient(120% 90% at 50% 50%, #1b4a8f 0%, ${DEEP} 70%)`,
    }}
  >
    <div
      style={{
        fontFamily: FONT,
        fontWeight: 800,
        fontSize: 64,
        color: "rgba(255,255,255,0.85)",
        letterSpacing: 4,
        textAlign: "center",
        padding: "0 80px",
      }}
    >
      {keyword || "工厂数字化"}
    </div>
  </AbsoluteFill>
);

const LowerThird = ({ brand, tagline }) => (
  <AbsoluteFill
    style={{
      height: 150,
      top: "auto",
      bottom: 18,
      alignItems: "center",
      justifyContent: "center",
      flexDirection: "column",
      gap: 10,
    }}
  >
    <div
      style={{
        fontFamily: FONT,
        fontWeight: 800,
        fontSize: 34,
        color: GOLD,
      }}
    >
      {brand} · 关注领行业落地模板
    </div>
    <div
      style={{
        fontFamily: FONT,
        fontSize: 24,
        color: "rgba(255,255,255,0.7)",
        letterSpacing: 1,
      }}
    >
      {tagline}
    </div>
  </AbsoluteFill>
);

const EndCard = ({ brand, tagline }) => (
  <AbsoluteFill
    style={{
      justifyContent: "center",
      alignItems: "center",
      flexDirection: "column",
      gap: 26,
      background: `radial-gradient(120% 80% at 50% 40%, #16386e 0%, ${DEEP} 70%)`,
    }}
  >
    <div
      style={{
        fontFamily: FONT,
        fontWeight: 900,
        fontSize: 130,
        color: "#fff",
        letterSpacing: 6,
      }}
    >
      {brand}
    </div>
    <div style={{ fontFamily: FONT, fontSize: 40, color: CYAN, letterSpacing: 2 }}>
      {tagline}
    </div>
    <div style={{ fontFamily: FONT, fontSize: 32, color: GOLD, fontWeight: 800 }}>
      关注获取行业落地模板
    </div>
  </AbsoluteFill>
);

export const AudioDriven = ({ item }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const brand = item.brand || "掌工厂";
  const tagline = item.tagline || "数字化管理 · MES · 生产效率提升";
  const segs = item.segments || [];

  // 总时长：优先配音时间线；静音降级时用 durationSec
  const totalDuration = item.totalDuration || item.durationSec || 60;
  const speechFrames = Math.round(totalDuration * fps);
  const endFrames = 90;
  const totalFrames = speechFrames + endFrames;

  const t = frame / fps;

  // 找当前激活段（配音时间线驱动）
  let active = null;
  if (segs.length) {
    for (const s of segs) {
      if (t >= s.start && t < s.end) {
        active = s;
        break;
      }
    }
    if (!active) {
      // 落在段间静音或尾部：取最后一个已开始的段（字幕延续）
      for (const s of segs) {
        if (t >= s.start) active = s;
      }
    }
  }
  // 静音降级：按字数均分
  if (!active && item.silent && item.sections) {
    const totalChars = item.sections.reduce(
      (a, s) => a + (s.text || "").length,
      0
    ) || 1;
    let acc = 0;
    for (const s of item.sections) {
      const f = Math.max(1, Math.round((speechFrames * (s.text || "").length) / totalChars));
      if (frame >= acc && frame < acc + f) {
        active = { tag: s.tag, text: s.text, assets: s.assets || [], start: acc / fps, end: (acc + f) / fps };
        break;
      }
      acc += f;
    }
    active = active || { tag: item.sections[0].tag, text: item.sections[0].text, assets: item.sections[0].assets || [] };
  }

  const pct = Math.min(100, Math.round((frame / totalFrames) * 100));

  if (frame >= speechFrames) {
    return (
      <AbsoluteFill style={{ backgroundColor: DEEP, fontFamily: FONT }}>
        <Background />
        <EndCard brand={brand} tagline={tagline} />
      </AbsoluteFill>
    );
  }

  const color = tagColor(active ? active.tag : "");
  const segDur = (active ? active.end - active.start : 2) || 2;
  const local = t - (active ? active.start : 0);
  const k = Math.min(1, Math.max(0, local / segDur));

  // B-roll：循环展示该段素材，缓慢 Ken Burns
  const assets = (active && active.assets) || [];
  let broll = null;
  if (assets.length) {
    const ai = Math.min(assets.length - 1, Math.floor(k * assets.length));
    const src = staticFile(assets[ai]);
    const sc = interpolate(k, [0, 1], [1.0, 1.08]);
    const tx = interpolate(k, [0, 1], [0, 24]);
    broll = (
      <AbsoluteFill style={{ backgroundColor: "#000" }}>
        <Img
          src={src}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            transform: `scale(${sc}) translateX(${tx}px)`,
          }}
        />
        <AbsoluteFill
          style={{
            background:
              "linear-gradient(180deg, rgba(10,31,68,0.78) 0%, rgba(10,31,68,0.25) 38%, rgba(10,31,68,0.82) 100%)",
          }}
        />
      </AbsoluteFill>
    );
  } else {
    const kw = active && active.text ? active.text.replace(/\*\*/g, "").slice(0, 12) : "";
    broll = <PlaceholderCard keyword={kw} />;
  }

  const inT = Math.min(1, local / 0.35);
  const op = inT;
  const y = interpolate(inT, [0, 1], [36, 0]);

  return (
    <AbsoluteFill style={{ backgroundColor: DEEP, fontFamily: FONT }}>
      {broll}
      <Background />
      <TopBar brand={brand} topic={item.topic || ""} author={item.author || ""} />
      <AbsoluteFill
        style={{
          justifyContent: "center",
          alignItems: "flex-start",
          padding: "0 96px",
          paddingTop: 40,
        }}
      >
        <div
          style={{
            opacity: op,
            transform: `translateY(${y}px)`,
            display: "flex",
            flexDirection: "column",
          }}
        >
          <LabelChip label={active ? active.tag : ""} color={color} />
          <div
            style={{
              fontFamily: FONT,
              fontWeight: 700,
              fontSize: 52,
              lineHeight: 1.45,
              color: "#fff",
              textShadow: "0 4px 24px rgba(0,0,0,0.55)",
              maxWidth: 900,
            }}
          >
            <Highlight text={active ? active.text : ""} color={color} />
          </div>
        </div>
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          alignItems: "flex-end",
          justifyContent: "flex-end",
          padding: "0 64px 36px",
        }}
      >
        <div
          style={{
            width: 200,
            height: 8,
            borderRadius: 4,
            overflow: "hidden",
            background: "rgba(255,255,255,0.12)",
          }}
        >
          <div
            style={{
              width: `${pct}%`,
              height: "100%",
              background: `linear-gradient(90deg, ${CYAN}, ${GOLD})`,
            }}
          />
        </div>
      </AbsoluteFill>
      <LowerThird brand={brand} tagline={tagline} />
    </AbsoluteFill>
  );
};
