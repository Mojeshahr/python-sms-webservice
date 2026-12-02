#!/usr/bin/env python3
"""SendTokenSingleConcatParam - ارسال قالب به یک شماره، با بدنه JSON.

مسیر معمول رمز یک‌بارمصرف. خط فرستنده ورودی ندارد؛ سامانه آن را از روی خود
قالب برمی‌دارد. همین واریانت POST را به کار ببرید، نه GET: در GET هم کلید
حساب و هم خود رمز داخل نشانی و لاگ وب‌سرور می‌نشینند.

مقدارهای قالب به ترتیب جای‌گاه در رشته p با جداکننده ; قرار می‌گیرند.
مقدار اول بارکد {1} است و مقدار دوم شهر {2}، نه ترتیب ظاهرشان در متن قالب.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v3/send-token-single-concat-param.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "ApiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "TemplateKey": "postcode",
    "Destination": 9121112222,
    "p": "BARCODE-AAA;شیراز",
}

request = urllib.request.Request(
    "https://www.payam-resan.com/api/V3/SendTokenSingleConcatParam",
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

# این متد UserTraceId در ورودی ندارد، پس در پاسخ None برمی‌گردد. اگر شناسه
# پی‌گیری لازم دارید، SendTokenMulti را حتی برای یک گیرنده هم می‌شود به کار برد.
for message in response["Result"]:
    print(f"شناسه {message['Id']} از خط {message['Sender']}")
    print(f"متن نهایی: {message['FinalText']}")
# docs:end
