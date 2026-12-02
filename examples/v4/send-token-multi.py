#!/usr/bin/env python3
"""SendTokenMulti - یک قالب، چند گیرنده.

پارامترها به ترتیب شماره جای‌گاه {1} و {2} و ... قرار می‌گیرند.
این متد حتی برای یک گیرنده هم userTraceId می‌پذیرد؛ مجوز OTP لازم است.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/send-token-multi.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "templateKey": os.environ.get("PAYAM_RESAN_TEMPLATE_KEY") or "verifycode",
    "recipients": [
        {
            "destination": 9121112222,
            "userTraceId": "1001",
            "parameters": ["123456"],
        },
        {
            "destination": 9121113333,
            "userTraceId": "1002",
            "parameters": ["654321"],
        },
    ],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/SendTokenMulti",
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
    print(f"خط: {message['sender']}، متن نهایی: {message['finalText']}")
# docs:end
