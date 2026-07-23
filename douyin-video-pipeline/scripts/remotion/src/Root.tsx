import { Composition } from "remotion";
import { AudioDriven } from "./AudioDriven";
import data from "./data.json";

export function calcDurationInFrames(item) {
  const dur = item.totalDuration || item.durationSec || 60;
  return Math.round(dur * 30) + 90; // 结尾行动卡 90 帧
}

export const RemotionRoot = () => {
  return (
    <>
      {data.map((item) => (
        <Composition
          key={item.n}
          id={"ZGC-" + String(item.n).padStart(2, "0")}
          component={AudioDriven}
          durationInFrames={calcDurationInFrames(item)}
          fps={30}
          width={1080}
          height={1920}
          defaultProps={{ item }}
        />
      ))}
    </>
  );
};
