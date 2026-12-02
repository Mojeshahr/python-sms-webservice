#!/usr/bin/env python3
"""SendBulk - یک متن به چند گیرنده، هر کدام با شناسه پی‌گیری خودتان.

روش پیشنهادی برای ارسال عملیاتی. کلید در بدنه درخواست می‌رود نه در نشانی،
و برای هر گیرنده UserTraceId می‌پذیرد تا گزارش تحویل را بدون نگه‌داشتن Id
سامانه بگیرید.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... PAYAM_RESAN_SENDER=... python3 examples/v3/send-bulk.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "ApiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "Sender": int(os.environ["PAYAM_RESAN_SENDER"]),
    "Text": "سفارش شما ثبت شد.",
    "Recipients": [
        {"Destination": 9121112222, "UserTraceId": 1001},
        {"Destination": 9121113333, "UserTraceId": 1002},
    ],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/api/V3/SendBulk",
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
