#!/usr/bin/env python3
"""GetToken - فهرست قالب‌ها و وضعیت تأیید آن‌ها.

این متد توکن ورود تولید نمی‌کند؛ key و textTemplate و status را می‌دهد.
در نسخه ۴، وضعیت ۴ یعنی رد قطعی؛ فیلد voiceTemplate در این پاسخ وجود ندارد.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/get-token.py
"""

# docs:start
import json
import os
import urllib.request

payload = {"apiKey": os.environ["PAYAM_RESAN_API_KEY"]}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/GetToken",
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

for template in response["result"]:
    sendable = "قابل ارسال" if template["status"] == 2 else "قابل ارسال نیست"
    print(f"{template['key']} ({sendable}): {template['textTemplate']}")
# docs:end
