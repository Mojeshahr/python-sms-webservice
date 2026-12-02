#!/usr/bin/env python3
"""phonebook/groups - گروه‌های دفترچه تلفن.

شناسه هر گروه برای افزودن و حذف مخاطب یا ارسال کمپین به کار می‌رود.
کلید باید مجوز Phonebook داشته باشد.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/phonebook-groups.py
"""

# docs:start
import json
import os
import urllib.request

payload = {"apiKey": os.environ["PAYAM_RESAN_API_KEY"]}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/phonebook/groups",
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

for group in response["result"]:
    count = group["contactCount"] if group["contactCount"] is not None else "نامشخص"
    print(f"{group['id']}: {group['name']}، تعداد: {count}")
# docs:end
