#!/usr/bin/env python3
"""phonebook/group - ساخت گروه دفترچه تلفن.

نام گروه الزامی است. groupId پاسخ را برای متدهای مخاطبان نگه دارید.
ساخت گروه چیزی ارسال نمی‌کند؛ کلید باید مجوز Phonebook داشته باشد.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/phonebook-group.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "name": "مشتریان نمونه",
    "note": "نمونه اتصال Python",
    "iconKey": None,
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/phonebook/group",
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

print(f"شناسه گروه: {response['result']['groupId']}")
# docs:end
