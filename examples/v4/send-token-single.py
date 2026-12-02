#!/usr/bin/env python3
"""SendTokenSingle - ارسال قالب تأییدشده به یک شماره.

کلید قالب را از GetToken بگیرید؛ مقدار ۲ یعنی تأییدشده.
این متد ورودی userTraceId ندارد؛ برای پی‌گیری دلخواه SendTokenMulti را بردارید.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/send-token-single.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "templateKey": os.environ.get("PAYAM_RESAN_TEMPLATE_KEY") or "verifycode",
    "destination": 9121112222,
    "p1": "123456",
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/SendTokenSingle",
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
