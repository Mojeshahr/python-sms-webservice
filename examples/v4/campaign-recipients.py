#!/usr/bin/env python3
"""campaign/recipients - گیرندگان و وضعیت هر کدام.

پس از recipientsSeeded برابر true در campaign/get این متد را اجرا کنید.
وضعیت گیرنده کمپین با StatusById فرق دارد؛ null یعنی هنوز ارسال نشده است.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... PAYAM_RESAN_CAMPAIGN_ID=... python3 examples/v4/campaign-recipients.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "campaignId": os.environ["PAYAM_RESAN_CAMPAIGN_ID"],
    "page": 1,
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/campaign/recipients",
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

print(f"صفحه {response['result']['page']} از {response['result']['totalPages']}، کل: {response['result']['totalCount']}")

for recipient in response["result"]["items"]:
    status = "هنوز ارسال نشده" if recipient["status"] is None else str(recipient["status"])
    print(f"{recipient['mobile']}: {status} — {recipient['statusTitle']}، {recipient['reducedCredit']} ریال")
    sent_at = recipient["sentAt"]
    print(f"زمان ارسال: {sent_at if sent_at is not None else 'ثبت نشده'}")

# برای صفحه بعد page را زیاد کنید؛ از totalPages جلوتر نروید.
# docs:end
