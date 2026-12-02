#!/usr/bin/env python3
"""SendTokenSingleConcatParam - پارامترهای قالب در نشانی.

نام رشته در query برابر P است و مقدارها با ; جدا می‌شوند.
POST ترجیح دارد؛ کلید و پارامترها در GET داخل نشانی و لاگ ثبت می‌شوند.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/send-token-single-concat-param-get.py
"""

# docs:start
import json
import os
import urllib.parse
import urllib.request

query = {
    "ApiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "TemplateKey": os.environ.get("PAYAM_RESAN_TEMPLATE_KEY") or "verifycode",
    "Destination": 9121112222,
    "P": "123456",
}

# متن و جداکننده‌ها با urlencode دقیقاً یک بار encode می‌شوند.
url = "https://www.payam-resan.com/uapi/v4/SendTokenSingleConcatParam?" + urllib.parse.urlencode(query)

request = urllib.request.Request(url, headers={"source-app": "fsc-python"})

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
