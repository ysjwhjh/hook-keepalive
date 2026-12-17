# -*- coding: utf-8 -*-
"""保活探针：定时访问 WorkBuddy 发布链接，防止平台因闲置回收沙箱。

用 Python 标准库（不依赖第三方包），一次运行登录首页并校验 200。
退出码：0=探活成功，1=探活失败（便于 Actions 失败通知）。
"""
import os
import sys
import time
import urllib.request

# 可被环境变量覆盖；默认就是当前已部署的 WorkBuddy 发布链接
URL = os.environ.get(
    "KEEPALIVE_URL",
    "https://hook-ai-detect.app.workbuddy.host/?sharecode=LBBUS5NYW5",
)
TIMEOUT = int(os.environ.get("KEEPALIVE_TIMEOUT", "30"))
# 顺便探一下首页（有些平台按“首页被访问”判活；带上 sharecode）
TRIES = int(os.environ.get("KEEPALIVE_TRIES", "2"))


def hit(url: str) -> int:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "keepalive-probe/1.0 (+github-actions)",
            "Cache-Control": "no-cache",
        },
    )
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return resp.status


def main() -> int:
    for attempt in range(1, TRIES + 1):
        try:
            code = hit(URL)
            print(f"[OK] {URL} -> HTTP {code} (attempt {attempt})")
            if 200 <= code < 400:
                return 0
        except Exception as e:  # noqa: BLE001
            print(f"[ERR] {URL} attempt {attempt}: {e}", file=sys.stderr)
        time.sleep(5)
    print("[FAIL] keepalive probe failed", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
