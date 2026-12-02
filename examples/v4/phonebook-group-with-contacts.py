#!/usr/bin/env python3
"""phonebook/group-with-contacts - ساخت گروه همراه مخاطبان.

شماره نامعتبر کل درخواست را رد می‌کند و شماره تکراری یک بار ذخیره می‌شود.
تعداد ردیف‌ها، تعداد درج‌شده و خطاهای ردیف‌ها را هم بررسی کنید.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/phonebook-group-with-contacts.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "name": "مشتریان نمونه",
    "contacts": [
        {"mobile": 9121112222, "firstName": "علی", "lastName": "احمدی"},
    ],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/phonebook/group-with-contacts",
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
print(f"ردیف‌ها: {response['result']['totalRows']}، درج‌شده: {response['result']['inserted']}")

for row in response["result"]["errors"]:
    problems = "، ".join(row["problems"])
    print(f"ردیف {row['index']}: {row['title']} — {problems}")

if response["result"]["errors"]:
    raise SystemExit(1)
# docs:end
