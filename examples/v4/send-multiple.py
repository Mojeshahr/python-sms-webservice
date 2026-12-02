#!/usr/bin/env python3
"""SendMultiple - متن و خط فرستنده جدا برای هر گیرنده.

برای پیام‌های شخصی‌سازی‌شده که یک متن مشترک ندارند.
این متد در sandbox ارائه نمی‌شود؛ فقط روی سرور عملیاتی در دسترس است.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... PAYAM_RESAN_SENDER=... python3 examples/v4/send-multiple.py
"""

# docs:start
import json
import os
import urllib.request

sender = int(os.environ["PAYAM_RESAN_SENDER"])

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "recipients": [
        {
            "sender": sender,
            "destination": 9121112222,
            "text": "آقای محمدی، سفارش شما ارسال شد.",
            "userTraceId": "1001",
        },
        {
            "sender": sender,
            "destination": 9121113333,
            "text": "خانم رضایی، سفارش شما ارسال شد.",
            "userTraceId": "1002",
        },
    ],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/SendMultiple",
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
