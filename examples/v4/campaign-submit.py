#!/usr/bin/env python3
"""campaign/submit - ساخت و نهایی‌سازی در یک درخواست.

این متد ارسال را نهایی می‌کند و در صورت خطا پیش‌نویس ساخته‌شده را حذف می‌کند.
اگر اول برآورد هزینه می‌خواهید، campaign/draft را بردارید.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... PAYAM_RESAN_SENDER=... python3 examples/v4/campaign-submit.py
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
    "https://www.payam-resan.com/uapi/v4/campaign/submit",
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
print(f"وضعیت: {response['result']['status']} — {response['result']['statusTitle']}")
scheduled = response["result"]["scheduledAt"]
print(f"زمان ارسال: {scheduled if scheduled is not None else 'فوری'}")
# docs:end
