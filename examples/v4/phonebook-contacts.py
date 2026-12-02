#!/usr/bin/env python3
"""phonebook/contacts - افزودن یا ویرایش مخاطبان.

اطلاعات شماره‌های موجود با مقدارهای جدید جایگزین می‌شود.
groupId را از متد ساخت یا فهرست گروه‌ها بگیرید؛ errors خالی یعنی پذیرش همه ردیف‌ها.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... PAYAM_RESAN_GROUP_ID=... python3 examples/v4/phonebook-contacts.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "groupId": os.environ["PAYAM_RESAN_GROUP_ID"],
    "contacts": [
        {"mobile": 9121112222, "firstName": "علی", "lastName": "احمدی"},
    ],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/phonebook/contacts",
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

for row in response["result"]["errors"]:
    problems = "، ".join(row["problems"])
    print(f"ردیف {row['index']}: {row['title']} — {problems}")

if response["result"]["errors"]:
    raise SystemExit(1)
# docs:end
