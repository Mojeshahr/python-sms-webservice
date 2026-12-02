#!/usr/bin/env python3
"""campaign/draft - ساخت پیش‌نویس و برآورد هزینه.

این متد چیزی ارسال نمی‌کند؛ برای ارسال باید پیش‌نویس را نهایی کنید.
canAfford و readyToSubmit و issues را پیش از نهایی‌سازی بررسی کنید.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... PAYAM_RESAN_SENDER=... python3 examples/v4/campaign-draft.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "title": "کمپین نمونه",
    "note": "نمونه اتصال Python",
    "sender": int(os.environ["PAYAM_RESAN_SENDER"]),
    "text": "سفارش شما ثبت شد.",
    # وقت محلی تهران، مثل 2026-12-03T10:00:00، بدون Z یا offset؛ مقدار None یعنی فوری.
    "sendTime": None,
    "recipients": [9121112222],
    # شناسه گروه‌های دفترچه تلفن را هم می‌توانید به این آرایه اضافه کنید.
    "phoneBookGroupIds": [],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/campaign/draft",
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

print(f"کمپین: {response['result']['campaignId']}")
print(f"گیرندگان: {response['result']['totalRecipients']}، حذف‌شده: {response['result']['excludedCount']}")
print(f"اعتبار لازم: {response['result']['requiredCredit']}، اعتبار فعلی: {response['result']['currentCredit']} ریال")
can_afford = "بله" if response["result"]["canAfford"] else "خیر"
ready = "بله" if response["result"]["readyToSubmit"] else "خیر"
print(f"اعتبار کافی: {can_afford}")
print(f"آماده ثبت: {ready}")

for issue in response["result"]["issues"]:
    print(f"نیاز به بررسی: {issue}")
# docs:end
