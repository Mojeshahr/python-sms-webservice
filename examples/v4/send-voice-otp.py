#!/usr/bin/env python3
"""SendVoiceOtp - خواندن کد با تماس صوتی.

شماره ثابت هم پذیرفته می‌شود. repeat برابر true کد را دوباره می‌خواند
و هزینه تماس بیشتر می‌شود؛ parts در پاسخ تعداد پالس قابل پرداخت است.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/send-voice-otp.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "destination": 9121112222,
    "code": "123456",
    "userTraceId": "1001",
    "repeat": False,
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/SendVoiceOtp",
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
