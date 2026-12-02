#!/usr/bin/env python3
"""TokenList - قالب‌های حساب، با کلید و متن و وضعیت تأییدشان.

برای پیدا کردن TemplateKey که متدهای ارسال قالب لازم دارند. این متد هم مثل
AccountInfo از بررسی اعتبار معاف است.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v3/token-list.py
"""

# docs:start
import json
import os
import urllib.request

payload = {"ApiKey": os.environ["PAYAM_RESAN_API_KEY"]}

request = urllib.request.Request(
    "https://www.payam-resan.com/api/V3/TokenList",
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

for template in response["Result"]:
    sendable = "قابل ارسال" if template["Status"] == 2 else "قابل ارسال نیست"
    print(f"{template['Key']} ({sendable}): {template['TextTemplate']}")
# docs:end
