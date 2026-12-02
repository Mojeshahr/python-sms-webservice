#!/usr/bin/env python3
"""StatusByUserTraceId - وضعیت پیامک با شناسه‌هایی که خودتان داده‌اید.

اگر UserTraceId را کلید رکورد پایگاه داده خودتان بگذارید، دیگر لازم نیست Id
سامانه را ذخیره کنید. این متد راه امن تشخیص ارسال تکراری هم هست: بعد از قطع
ارتباط، اول اینجا بپرسید ثبت شده یا نه.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v3/status-by-user-trace-id.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "ApiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "UserTraceIds": [1001, 1002],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/api/V3/StatusByUserTraceId",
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
    # کد ۸ یعنی این شناسه در حساب شما نیست. بعد از یک timeout، همین یعنی
    # ارسال ثبت نشده و می‌توانید با خیال راحت دوباره بفرستید.
    if message["StatusCode"] == 8:
        print(f"{message['UserTraceId']}: ثبت نشده")
        continue

    print(f"{message['UserTraceId']}: {message['Status']}")
# docs:end
