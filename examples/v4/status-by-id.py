#!/usr/bin/env python3
"""StatusById - گزارش تحویل با شناسه پیام.

شناسه‌ها رشته‌اند. دسته‌ای و با فاصله چند دقیقه بپرسید.
شرط را روی statusCode بگذارید، نه شرح فارسی status.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/status-by-id.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "ids": ["516000000000000001", "516000000000000002"],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/StatusById",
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

# شرط را روی statusCode بگذارید، نه متن فارسی status.
PENDING = {0, 1, 2, 3, 10}

for message in response["result"]:
    again = " (بعداً دوباره بپرسید)" if message["statusCode"] in PENDING else ""
    print(f"{message['id']}: {message['status']}{again}")
    if message["rejectionReason"] is not None:
        print(f"دلیل رد: {message['rejectionReason']}")
# docs:end
