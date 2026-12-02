#!/usr/bin/env python3
"""campaign/draft/finalize - نهایی‌سازی پیش‌نویس.

این متد ارسال را نهایی می‌کند؛ برخلاف submit، خطا پیش‌نویس را حذف نمی‌کند.
campaignId را از پاسخ ساخت پیش‌نویس بگیرید و ابتدا هزینه و issues را بررسی کنید.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... PAYAM_RESAN_CAMPAIGN_ID=... python3 examples/v4/campaign-draft-finalize.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "campaignId": os.environ["PAYAM_RESAN_CAMPAIGN_ID"],
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/campaign/draft/finalize",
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
# مقدار None در پاسخ نهایی‌سازی لزوماً زمان ارسال را مشخص نمی‌کند؛ وضعیت را هم بررسی کنید.
scheduled = response["result"]["scheduledAt"]
print(f"زمان ارسال: {scheduled if scheduled is not None else 'در پاسخ مشخص نشده'}")
# docs:end
