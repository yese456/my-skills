# -*- coding: utf-8 -*-
"""抖音视频流水线 · Phase 1 环境自检与安装。

子命令：
  --check         检测 ffmpeg / node / chrome / .env 密钥 / 腾讯云凭证 / 腾讯云 SDK
                  / media-downloader 图库 Key / SenseAudio Key / TTS SDK / requests
  --install-deps  在当前(托管)Python 安装 tencentcloud-sdk-python-asr、tencentcloud-sdk-python-tts、requests

输出：状态表(JSON 到 stdout) + 人类可读摘要。退出码 0=核心就绪, 非0=有缺失。
注意：BGM(material) 为可选增强，缺失时流水线自动降级（占位素材 / 无 BGM），不阻断主流程。
"""
import os, sys, json, subprocess, shutil

def _find_chrome():
    home = os.path.expanduser("~")
    candidates = [
        r"C:/Program Files/Google/Chrome/Application/chrome.exe",
        r"C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
        os.path.join(home, "AppData/Local/Google/Chrome/Application/chrome.exe"),
        os.path.join(home, "AppData/Local/Chromium/Application/chrome.exe"),
        r"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    found = shutil.which("chrome") or shutil.which("google-chrome") or shutil.which("msedge")
    return found or ""

def _load_dotenv(path=".env"):
    if not os.path.exists(path):
        return {}
    env = {}
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
    return env

def _have(tool):
    return bool(shutil.which(tool))

def _have_py(mod):
    try:
        __import__(mod)
        return True
    except Exception:
        return False

def _validate_tencent_creds(secret_id, secret_key):
    """用假 task_id 调用 DescribeTaskStatus 探测凭证有效性。返回 (ok, msg)。"""
    try:
        from tencentcloud.common import credential
        from tencentcloud.common.profile.client_profile import ClientProfile
        from tencentcloud.common.profile.http_profile import HttpProfile
        from tencentcloud.asr.v20190614 import asr_client, models
    except Exception as e:
        return False, "SDK未安装: " + str(e)
    try:
        cred = credential.Credential(secret_id, secret_key)
        hp = HttpProfile(); hp.endpoint = "asr.tencentcloudapi.com"
        cp = ClientProfile(); cp.httpProfile = hp
        client = asr_client.AsrClient(cred, "", cp)
        req = models.DescribeTaskStatusRequest()
        req.from_json_string(json.dumps({"TaskId": 1}))
        client.DescribeTaskStatus(req)
        return True, "有效(任务不存在属正常)"
    except Exception as e:
        code = getattr(e, "code", "") or str(e)
        if "AuthFailure" in code or "SecretId" in code or "InvalidSecretId" in code:
            return False, "凭证无效: " + code
        if "ResourceNotFound" in code or "NotFound" in code:
            return True, "有效(任务不存在属正常)"
        return True, "鉴权通过(探测返回: " + code + ")"

def check():
    dot = _load_dotenv()
    sid = dot.get("TENCENT_SECRET_ID", "")
    sk = dot.get("TENCENT_SECRET_KEY", "")
    chrome = _find_chrome()
    pexels = dot.get("PEXELS_API_KEY", "") or os.environ.get("PEXELS_API_KEY", "")
    unsplash = dot.get("UNSPLASH_ACCESS_KEY", "") or os.environ.get("UNSPLASH_ACCESS_KEY", "")
    pixabay = dot.get("PIXABAY_API_KEY", "") or os.environ.get("PIXABAY_API_KEY", "")
    sense = dot.get("SENSEAUDIO_API_KEY", "") or os.environ.get("SENSEAUDIO_API_KEY", "")
    status = {
        "ffmpeg": _have("ffmpeg"),
        "node_npm": _have("node") or _have("npm"),
        "chrome": bool(chrome),
        "chrome_path": chrome,
        "env_file": os.path.exists(".env"),
        "tencent_secret_id": bool(sid),
        "tencent_secret_key": bool(sk),
        "tencent_sdk_asr": _have_py("tencentcloud.asr.v20190614"),
        "tencent_sdk_tts": _have_py("tencentcloud.tts.v20190823"),
        "tencent_creds_valid": None,
        "requests": _have_py("requests"),
        "media_keys": bool(pexels or unsplash or pixabay),
        "media_pexels": bool(pexels), "media_pixabay": bool(pixabay), "media_unsplash": bool(unsplash),
        "senseaudio_key": bool(sense),
        "connectors": "需 agent 用 MCP 测试 Agentkey/douyin-mcp",
    }
    if status["tencent_sdk_asr"] and sid and sk:
        ok, msg = _validate_tencent_creds(sid, sk)
        status["tencent_creds_valid"] = ok
        status["tencent_creds_msg"] = msg
    # 写入 .env 里的 CHROME_PATH（若检测到且 .env 尚无）
    if chrome and os.path.exists(".env") and "CHROME_PATH" not in dot:
        with open(".env", "a", encoding="utf-8") as f:
            f.write("\nCHROME_PATH=" + chrome + "\n")
    print(json.dumps(status, ensure_ascii=False, indent=2))
    core = (status["ffmpeg"] and status["node_npm"] and status["chrome"]
            and status["tencent_secret_id"] and status["tencent_secret_key"]
            and status["tencent_sdk_asr"] and status["tencent_creds_valid"]
            and status["requests"])
    print("\n=== 自检摘要 ===")
    for k, v in status.items():
        if k in ("chrome_path", "tencent_creds_msg", "connectors", "media_pexels", "media_pixabay", "media_unsplash"):
            continue
        print(f"  [{'OK' if v else 'X'}] {k}: {v}")
    print("  [可选] media_keys(素材):", "已配置" if status["media_keys"] else "未配置→占位素材降级")
    print("  [可选] senseaudio_key(BGM):", "已配置" if sense else "未配置→无BGM降级")
    print("  [需确认] connectors: Agentkey + douyin-mcp 需连接")
    print("\n核心环境就绪:", "是 ✅" if core else "否 ❌ (见上方 X 项)")
    sys.exit(0 if core else 1)

def install_deps():
    print("[install] 安装 tencentcloud-sdk-python-asr / -tts / requests ...")
    r = subprocess.run([sys.executable, "-m", "pip", "install", "-q",
                        "tencentcloud-sdk-python-asr", "tencentcloud-sdk-python-tts", "requests"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("安装失败:\n", r.stderr)
        sys.exit(r.returncode)
    print("[install] 完成。可重新运行 --check 校验。")

if __name__ == "__main__":
    if "--install-deps" in sys.argv:
        install_deps()
    else:
        check()
