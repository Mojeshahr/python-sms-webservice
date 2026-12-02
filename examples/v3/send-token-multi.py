#!/usr/bin/env python3
"""SendTokenMulti - یک قالب، چند گیرنده، مقادیر متفاوت.

پارامترها اینجا آرایه‌اند، نه p1 تا p10. درایه اول به {1} می‌نشیند، دومی به
{2} و همین‌طور تا آخر: ترتیب از شماره جای‌گاه می‌آید، نه از جایی که در متن
قالب دیده می‌شود.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v3/send-token-multi.py
"""

# docs:start
import json
import os
import urllib.request

# قالب نمونه: «مرسوله شما از {2} تحویل پست شد. بارکد مرسوله پستی: {1}»
payload = {
    "ApiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "TemplateKey": "postcode",
    "Recipients": [
        {
            "Destination": 9121112222,
            "UserTraceId": 1001,
            "Parameters": ["BARCODE-AAA", "شیراز"],
        },
        {
            "Destination": 9121113333,
            "UserTraceId": 1002,
            "Parameters": ["BARCODE-BBB", "تبریز"],
        },
    ],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/api/V3/SendTokenMulti",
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

for message in response["Result"]:
    print(f"{message['UserTraceId']} => {message['FinalText']}")
# docs:end
