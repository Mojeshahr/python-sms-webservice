#!/usr/bin/env python3
"""phonebook/contacts/remove - حذف مخاطبان یک گروه.

شماره‌های mobiles از گروه مشخص‌شده حذف می‌شوند، نه خود گروه.
نتیجه removed تعداد مخاطبان حذف‌شده را نشان می‌دهد.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... PAYAM_RESAN_GROUP_ID=... python3 examples/v4/phonebook-contacts-remove.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "groupId": os.environ["PAYAM_RESAN_GROUP_ID"],
    "mobiles": [9121112222],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/phonebook/contacts/remove",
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

print(f"گروه {response['result']['groupId']}، حذف‌شده: {response['result']['removed']}")
# docs:end
