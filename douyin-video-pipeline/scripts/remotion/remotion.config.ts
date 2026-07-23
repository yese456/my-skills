import { Config } from "@remotion/cli/config";

// 使用系统 Chrome（无需下载 Chromium）。可被 render.mjs 的 --chrome 覆盖。
Config.setBrowserExecutable(
  process.env.CHROME_PATH || "C:/Program Files/Google/Chrome/Application/chrome.exe"
);
Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
Config.setConcurrency(2);
