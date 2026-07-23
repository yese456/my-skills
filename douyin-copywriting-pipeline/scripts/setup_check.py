# -*- coding: utf-8 -*-
"""抖音文案流水线 · Phase 1 环境自检与安装。

子命令：
  --check         检测 ffmpeg / .env 腾讯云 ASR 密钥 / 腾讯云 ASR SDK / requests
  --install-deps  在当前 Python 安装 tencentcloud-sdk-python-asr、requests

输出：状态表(JSON 到 stdout) + 人类可读摘要。退出码 0=核心就绪, 非0=有缺失。
注意：本 Skill 不需要 Node、Chrome、TTS、图库、SenseAudio、Remotion。
"""
import os, sys, json, subprocess, shutil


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
    sid = dot.get("TENCENT_SECRET_ID", "") or os.environ.get("TENCENT_SECRET_ID", "")
    sk = dot.get("TENCENT_SECRET_KEY", "") or os.environ.get("TENCENT_SECRET_KEY", "")
    status = {
        "ffmpeg": _have("ffmpeg"),
        "env_file": os.path.exists(".env"),
        "tencent_secret_id": bool(sid),
        "tencent_secret_key": bool(sk),
        "tencent_sdk_asr": _have_py("tencentcloud.asr.v20190614"),
        "requests": _have_py("requests"),
        "tencent_creds_valid": None,
        "connectors": "需 agent 用 MCP 测试 Agentkey；douyin-mcp 为下载地址失效时的可选补充",
    }
    if status["tencent_sdk_asr"] and sid and sk:
        ok, msg = _validate_tencent_creds(sid, sk)
        status["tencent_creds_valid"] = ok
        status["tencent_creds_msg"] = msg

    print(json.dumps(status, ensure_ascii=False, indent=2))
    core = (status["ffmpeg"]
            and status["tencent_secret_id"] and status["tencent_secret_key"]
            and status["tencent_sdk_asr"] and status["tencent_creds_valid"]
            and status["requests"])
    print("\n=== 自检摘要 ===")
    for k, v in status.items():
        if k in ("tencent_creds_msg", "connectors"):
            continue
        print(f"  [{'OK' if v else 'X'}] {k}: {v}")
    print("  [需确认] connectors: Agentkey 必需；douyin-mcp 可选")
    print("\n核心环境就绪:", "是" if core else "否（见上方 X 项）")
    sys.exit(0 if core else 1)


def install_deps():
    print("[install] 安装 tencentcloud-sdk-python-asr / requests ...")
    r = subprocess.run([sys.executable, "-m", "pip", "install", "-q",
                        "tencentcloud-sdk-python-asr", "requests"],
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
