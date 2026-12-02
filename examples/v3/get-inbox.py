#!/usr/bin/env python3
"""GetInbox - پیامک‌هایی که کاربران به خطوط حساب شما فرستاده‌اند.

این یک استعلام است، نه webhook: سامانه چیزی به سرور شما نمی‌فرستد و باید
خودتان دوره‌ای صدایش بزنید. فاصله را کمتر از چند دقیقه نگذارید، وگرنه به
خطای ۲۰ می‌خورید.

هر فراخوانی کل صندوق ورودی را می‌خواند و پیام‌های بازگردانده‌شده را برای
همیشه حذف می‌کند؛ پیش از فراخوانی بعدی آن‌ها را در پایگاه داده ذخیره کنید.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v3/get-inbox.py
"""

# docs:start
import json
import os
import urllib.request

payload = {"ApiKey": os.environ["PAYAM_RESAN_API_KEY"]}

request = urllib.request.Request(
    "https://www.payam-resan.com/api/V3/GetInbox",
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

# پیام‌های این پاسخ برای همیشه از صندوق حذف شده‌اند؛ آن‌ها را ذخیره کنید.
for sms in response["Result"]:
    # نام فیلد فرستنده در خود سرویس Form است، نه From. دنبال From نگردید.
    print(f"{sms['Time']}  {sms['Form']} -> {sms['To']}: {sms['Text']}")
# docs:end
