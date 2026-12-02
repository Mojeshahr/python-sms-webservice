#!/usr/bin/env python3
"""SendTokenSingleConcatParam - پارامترهای قالب در یک رشته.

مقدارها با ; و به ترتیب شماره جای‌گاه در p قرار می‌گیرند.
نام ورودی در POST برابر p و در GET برابر P است؛ شناسه پی‌گیری ورودی ندارد.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/send-token-single-concat-param.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "templateKey": os.environ.get("PAYAM_RESAN_TEMPLATE_KEY") or "verifycode",
    "destination": 9121112222,
    "p": "123456",
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/SendTokenSingleConcatParam",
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
