#!/usr/bin/env python3
"""GetInbox - پیام‌های ورودی خوانده‌نشده.

پیام‌های بازگشتی خوانده‌شده محسوب می‌شوند؛ آن‌ها را بلافاصله ذخیره کنید.
در cron اجرا کنید، نه با هر بار نمایش صفحه. فیلد فرستنده در v4 برابر from است.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/get-inbox.py
"""

# docs:start
import json
import os
import urllib.request

payload = {"apiKey": os.environ["PAYAM_RESAN_API_KEY"]}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/GetInbox",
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

# پیام‌های بازگشتی خوانده‌شده محسوب می‌شوند؛ آن‌ها را ذخیره کنید.
for sms in response["result"]:
    # زمان به وقت تهران و با قالب yyyy-MM-dd HH:mm:ss است.
    print(f"{sms['id']}  {sms['time']}  {sms['from']} -> {sms['to']}: {sms['text']}")
# docs:end
