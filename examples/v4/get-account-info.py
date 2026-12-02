#!/usr/bin/env python3
"""GetAccountInfo - اعتبار و خطوط مجاز کلید.

برای آزمودن اتصال، این متد را اول اجرا کنید؛ چیزی ارسال نمی‌کند.
مبلغ credit به ریال است و availableSenders خطوط مجاز همین کلید هستند.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/get-account-info.py
"""

# docs:start
import json
import os
import urllib.request

payload = {"apiKey": os.environ["PAYAM_RESAN_API_KEY"]}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/GetAccountInfo",
    data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
    headers={
        "Content-Type": "application/json; charset=utf-8",
        "source-app": "fsc-python",
    },
)

with urllib.request.urlopen(request, timeout=30) as answer:
    response = json.load(answer)

if not response["success"]:
    if response["moreInfo"]:
        print(f"جزئیات: {response['moreInfo']}")
    raise SystemExit(f"ناموفق. کد {response['errorCode']}: {response['error']}")

print(f"اعتبار: {response['result']['credit']} ریال")

for line in response["result"]["availableSenders"]:
    print(f"خط: {line}")
# docs:end
