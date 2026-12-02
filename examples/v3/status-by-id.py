#!/usr/bin/env python3
"""StatusById - وضعیت پیامک با شناسه‌هایی که متد ارسال برگردانده است.

دسته‌ای بپرسید، نه یکی‌یکی. فاصله استعلام‌ها را هم کمتر از چند دقیقه
نگذارید، وگرنه به خطای ۲۰ می‌خورید.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v3/status-by-id.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "ApiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "Ids": [9903211, 9903212],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/api/V3/StatusById",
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

# شرط را روی StatusCode بگذارید، نه روی متن Status. این پنج کد یعنی هنوز در
# راه است و باید بعداً دوباره استعلام کنید، نه اینکه دوباره بفرستید.
PENDING = {0, 1, 2, 3, 10}

for message in response["Result"]:
    again = " (بعداً دوباره بپرسید)" if message["StatusCode"] in PENDING else ""
    print(f"{message['Id']}: {message['Status']}{again}")
# docs:end
