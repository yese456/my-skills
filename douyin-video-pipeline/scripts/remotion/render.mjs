import { bundle } from "@remotion/bundler";
import { renderMedia, selectComposition } from "@remotion/renderer";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

// ---- 参数 ----
const argv = process.argv.slice(2);
const getArg = (name, def) => {
  const i = argv.indexOf(name);
  return i >= 0 ? argv[i + 1] : def;
};
const dataPath = getArg("--data", path.join(__dirname, "src/data.json"));
const outDir = getArg("--out", path.join(__dirname, "render"));
const CHROME = getArg(
  "--chrome",
  process.env.CHROME_PATH || "C:/Program Files/Google/Chrome/Application/chrome.exe"
);
const CONCURRENCY = parseInt(getArg("--concurrency", "6"), 10);

const data = JSON.parse(fs.readFileSync(dataPath, "utf-8"));
fs.mkdirSync(outDir, { recursive: true });

console.log(`[render] bundling ${path.join(__dirname, "src/index.tsx")} ...`);
const b = await bundle({ entryPoint: path.join(__dirname, "src/index.tsx"), outDir: path.join(__dirname, ".remotion") });
const serveUrl = typeof b === "string" ? b : b.serveUrl;
console.log(`[render] bundled -> ${serveUrl}`);

let ok = 0, fail = 0;
for (const item of data) {
  const num = String(item.n).padStart(2, "0");
  const id = "ZGC-" + num;
  const output = path.join(outDir, `zgc-${num}.mp4`);
  console.log(`\n[render] #${num} @${item.author} -> ${output}`);
  try {
    const composition = await selectComposition({ serveUrl, id, inputProps: { item } });
    await renderMedia({
      serveUrl,
      composition,
      inputProps: { item },
      outputLocation: output,
      codec: "h264",
      imageFormat: "jpeg",
      concurrency: CONCURRENCY,
      browserExecutable: CHROME,
      chromiumOptions: { args: ["--no-sandbox", "--disable-gpu"] },
      overwrite: true,
      onProgress: ({ progress }) => {
        if (progress === 1) console.log(`[render] #${num} 100% DONE`);
      },
    });
    const sz = fs.statSync(output).size;
    console.log(`[render] #${num} written (${(sz / 1024 / 1024).toFixed(2)} MB)`);
    ok++;
  } catch (e) {
    console.error(`[render] #${num} FAILED:`, e.message);
    fail++;
  }
}
console.log(`\n[render] DONE ok=${ok} fail=${fail}`);
if (fail > 0) process.exit(1);
