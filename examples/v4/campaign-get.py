#!/usr/bin/env python3
"""campaign/get - پیشرفت و هزینه خالص کمپین.

reducedCredit مبلغ کسرشده منهای مبلغ برگشتی و به ریال است.
فهرست گیرندگان فقط پس از recipientsSeeded برابر true آماده دریافت است.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... PAYAM_RESAN_CAMPAIGN_ID=... python3 examples/v4/campaign-get.py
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
    "https://www.payam-resan.com/uapi/v4/campaign/get",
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

print(f"کمپین: {response['result']['campaignId']}، {response['result']['title']}")
print(f"وضعیت: {response['result']['status']} — {response['result']['statusTitle']}")
print(f"پیشرفت: {response['result']['processed']} از {response['result']['total']} ({response['result']['percent']}٪)")
print(f"هزینه خالص: {response['result']['reducedCredit']} ریال")
seeded = "بله" if response["result"]["recipientsSeeded"] else "خیر"
print(f"گیرندگان آماده‌اند: {seeded}")

for count in response["result"]["statusCounts"]:
    # این status از جدول گیرندگان کمپین است، نه جدول StatusById.
    print(f"{count['status']}: {count['title']} — {count['count']}")
# docs:end
