#!/usr/bin/env python3
"""Send - ساده‌ترین ارسال، یک متن به چند شماره با یک درخواست GET.

برای آزمایش سریع خوب است. در محیط عملیاتی SendBulk را بردارید: کلید را از
نشانی بیرون می‌برد و برای هر گیرنده شناسه پی‌گیری می‌پذیرد.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... PAYAM_RESAN_SENDER=... python3 examples/v3/send.py
"""

# docs:start
import json
import os
import urllib.parse
import urllib.request

query = {
    "ApiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "Sender": int(os.environ["PAYAM_RESAN_SENDER"]),
    "Text": "کد تأیید شما ۱۲۳۴۵۶ است",
    "Recipients": "9121112222,9121113333",
}

# urlencode دقیقاً یک بار encode می‌کند. اگر متن را خودتان هم پیش از این
# quote کنید، پیامک با نویسه‌های %D8 به گوشی می‌رسد.
url = "https://www.payam-resan.com/api/V3/Send?" + urllib.parse.urlencode(query)

request = urllib.request.Request(url, headers={"source-app": "fsc-python"})

with urllib.request.urlopen(request, timeout=30) as answer:
    response = json.load(answer)

if not response["Success"]:
    raise SystemExit(f"ناموفق. کد {response['ErrorCode']}: {response['Error']}")

for message in response["Result"]:
    print(f"شناسه {message['Id']}")
# docs:end
