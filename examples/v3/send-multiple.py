#!/usr/bin/env python3
"""SendMultiple - متن و خط فرستنده جدا برای هر گیرنده.

برای پیام‌های شخصی‌سازی‌شده که با یک قالب ثابت پوشش داده نمی‌شوند. برخلاف
SendBulk، اینجا Text و Sender در سطح هر گیرنده تعریف می‌شوند.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... PAYAM_RESAN_SENDER=... python3 examples/v3/send-multiple.py
"""

# docs:start
import json
import os
import urllib.request

sender = int(os.environ["PAYAM_RESAN_SENDER"])

payload = {
    "ApiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "Recipients": [
        {
            "Sender": sender,
            "Destination": 9121112222,
            "Text": "آقای محمدی، سفارش شما ارسال شد.",
            "UserTraceId": 1001,
        },
        {
            "Sender": sender,
            "Destination": 9121113333,
            "Text": "خانم رضایی، سفارش شما ارسال شد.",
            "UserTraceId": 1002,
        },
    ],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/api/V3/SendMultiple",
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

for message in response["Result"]:
    print(f"{message['UserTraceId']} => شناسه {message['Id']}")
# docs:end
