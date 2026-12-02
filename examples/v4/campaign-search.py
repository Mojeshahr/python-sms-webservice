#!/usr/bin/env python3
"""campaign/search - جست‌وجوی کمپین‌های API.

از جدید به قدیم، با فیلتر عنوان، یادداشت، وضعیت یا زمان ایجاد جست‌وجو کنید.
صفحه‌بندی از ۱ شروع می‌شود؛ اندازه صفحه را سرور تعیین می‌کند.

جز کتابخانه استاندارد پایتون به چیزی وابسته نیست. کپی کنید و در پروژه
خودتان اجرا کنید.

    PAYAM_RESAN_API_KEY=... python3 examples/v4/campaign-search.py
"""

# docs:start
import json
import os
import urllib.request

payload = {
    "apiKey": os.environ["PAYAM_RESAN_API_KEY"],
    "titleContains": None,
    "noteContains": None,
    # مقدار None یعنی همه؛ ۱ در جریان، ۲ نیازمند بررسی، ۳ پایان‌یافته.
    "state": None,
    # وقت تهران با قالب YYYY-MM-DDTHH:mm:ss، بدون Z یا offset.
    "createdFrom": None,
    "createdTo": None,
    "page": 1,
}

request = urllib.request.Request(
    "https://www.payam-resan.com/uapi/v4/campaign/search",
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

for campaign in response["result"]["items"]:
    print(f"{campaign['campaignId']}: {campaign['title']} — {campaign['statusTitle']}")

# برای صفحه بعد page را زیاد کنید؛ از totalPages جلوتر نروید.
# docs:end
