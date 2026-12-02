#!/usr/bin/env python3
"""SendTokenSingleConcatParam با GET - همان ارسال قالب، با ورودی در نشانی.

برای آزمایش دستی مناسب است، برای محیط عملیاتی نه: در GET هم کلید حساب و هم
مقدار رمز یک‌بارمصرف داخل نشانی می‌نشینند و در لاگ وب‌سرور و هدر Referer
ثبت می‌شوند. واریانت POST را بردارید.

مقدارهای قالب به ترتیب جای‌گاه در رشته p با جداکننده ; قرار می‌گیرند.
مقدار اول بارکد {1} است و مقدار دوم شهر {2}، نه ترتیب ظاهرشان در متن قالب.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v3/send-token-single-concat-param-get.py
"""

# docs:start
import json
import os
import urllib.parse
import urllib.request

query = {
    "ApiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "TemplateKey": "postcode",
    "Destination": 9121112222,
    "p": "BARCODE-AAA;شیراز",
}

url = "https://www.payam-resan.com/api/V3/SendTokenSingleConcatParam?" + urllib.parse.urlencode(query)

request = urllib.request.Request(url, headers={"source-app": "fsc-python"})

with urllib.request.urlopen(request, timeout=30) as answer:
    response = json.load(answer)

if not response["Success"]:
    raise SystemExit(f"ناموفق. کد {response['ErrorCode']}: {response['Error']}")

for message in response["Result"]:
    print(f"شناسه {message['Id']}، متن نهایی: {message['FinalText']}")
# docs:end
