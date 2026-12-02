#!/usr/bin/env python3
"""SendBulk - یک متن مشترک به چند گیرنده.

کلید در بدنه JSON می‌رود و هر گیرنده شناسه پی‌گیری خودش را دارد.
پس از timeout، پیش از ارسال دوباره StatusByUserTraceId را بپرسید.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... PAYAM_RESAN_SENDER=... python3 examples/v4/send-bulk.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "sender": int(os.environ["PAYAM_RESAN_SENDER"]),
    "text": "سفارش شما ثبت شد.",
    "recipients": [
        {"destination": 9121112222, "userTraceId": "1001"},
        {"destination": 9121113333, "userTraceId": "1002"},
    ],
    # وقت محلی تهران، مثل 2026-12-03T10:00:00، بدون Z یا offset؛ مقدار None یعنی فوری.
    "sendTime": None,
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/SendBulk",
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

# شناسه‌های پیام و پیگیری رشته‌اند؛ آن‌ها را به عدد تبدیل نکنید.
for message in response["result"]:
    print(f"{message['userTraceId']} => شناسه {message['id']}")
    print(f"پارت: {message['parts']}، هزینه: {message['credit']} ریال")
# docs:end
