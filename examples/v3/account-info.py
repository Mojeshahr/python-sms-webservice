#!/usr/bin/env python3
"""AccountInfo - اعتبار باقی‌مانده و خطوط فعال حساب.

سبک‌ترین متد سرویس و بهترین راه آزمودن کلید: چیزی ارسال نمی‌کند، اعتباری
مصرف نمی‌کند، و حتی با اعتبار صفر هم جواب می‌دهد.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v3/account-info.py
"""

# docs:start
import json
import os
import urllib.request

payload = {"ApiKey": os.environ["PAYAM_RESAN_API_KEY"]}

request = urllib.request.Request(
    "https://www.payam-resan.com/api/V3/AccountInfo",
    data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
    headers={
        "Content-Type": "application/json; charset=utf-8",
        "source-app": "fsc-python",
    },
)

with urllib.request.urlopen(request, timeout=30) as answer:
    response = json.load(answer)

if not response["Success"]:
    raise SystemExit(f"ناموفق. کد {response['ErrorCode']}: {response['Error']}")

print(f"اعتبار: {response['Result']['Credit']}")

for line in response["Result"]["AvailableSenders"]:
    print(f"خط: {line}")
# docs:end
