#!/usr/bin/env python3
"""StatusByUserTraceId - گزارش تحویل با شناسه خودتان.

پس از timeout، پیش از ارسال دوباره، ثبت شدن پیام را اینجا بررسی کنید.
کد ۸ یعنی شناسه یافت نشد؛ ۰، ۱، ۲، ۳ و ۱۰ را بعداً دوباره استعلام کنید.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/status-by-user-trace-id.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "userTraceIds": ["1001", "1002"],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/StatusByUserTraceId",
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

# شرط را روی statusCode بگذارید، نه متن فارسی status.
PENDING = {0, 1, 2, 3, 10}

for message in response["result"]:
    if message["statusCode"] == 8:
        print(f"{message['userTraceId']}: ثبت نشده")
        continue

    again = " (بعداً دوباره بپرسید)" if message["statusCode"] in PENDING else ""
    print(f"{message['userTraceId']}: {message['status']}{again}")
    if message["rejectionReason"] is not None:
        print(f"دلیل رد: {message['rejectionReason']}")
# docs:end
