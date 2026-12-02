<div align="center">

<a href="https://payam-resan.com">
  <img src=".github/assets/logo.svg" width="64" height="64" alt="پیام رسان">
</a>

<h1>نمونه‌کدهای Python وب‌سرویس پیام رسان</h1>

اتصال به وب‌سرویس <a href="https://payam-resan.com"><b>پنل پیامکی پیام رسان</b></a> با Python<br>
یک فایل قابل اجرا به‌ازای هر متد سرویس، بدون هیچ وابستگی

[![API](https://img.shields.io/badge/API-V3%20%7C%20V4-0a7cbd)](https://payam-resan.com)
[![Python](https://img.shields.io/badge/Python-3.8%2B-3776ab)](https://python.org)
[![Dependencies](https://img.shields.io/badge/dependencies-none-2ea44f)](#شروع-سریع)
[![License](https://img.shields.io/badge/license-MIT-6e7781)](LICENSE)

<b>فارسی</b> · <a href="README.en.md">English</a>

</div>

<sub>دنبال زبان دیگری هستید؟ همین نمونه‌ها برای زبان‌های دیگر هم در
[github.com/Mojeshahr](https://github.com/Mojeshahr) هست.</sub>

---

## شروع سریع

```bash
git clone https://github.com/Mojeshahr/python-sms-webservice.git
cd python-sms-webservice

export PAYAM_RESAN_API_KEY='123456-XXXXXXXXXXXXXXX'
export PAYAM_RESAN_SENDER='30004040'

python3 examples/v4/get-account-info.py
```

نه نصبی لازم است و نه محیط مجازی. نمونه‌ها فقط از کتابخانه استاندارد پایتون
استفاده می‌کنند، یعنی `urllib` و `json`.

برای نسخه ۴ با [نمونه اطلاعات حساب](examples/v4/get-account-info.py) شروع کنید؛
این متد پیامکی ارسال نمی‌کند. برای اتصال موجود نسخه ۳، از
[نمونه اطلاعات حساب نسخه ۳](examples/v3/account-info.py) استفاده کنید که با اعتبار صفر هم پاسخ می‌دهد.
نمونه‌ها متغیرهای محیطی را مستقیم می‌خوانند و فایل `.env` را بارگذاری نمی‌کنند.

## کدام متد را انتخاب کنم

برای نسخه ۳ از متدهای زیر استفاده کنید. برای اتصال تازه، بخش نسخه ۴ را ببینید.

برای ارسال متن آزاد در محیط عملیاتی، `send-bulk.py`. کلید را از نشانی بیرون
نگه می‌دارد و برای هر گیرنده شناسه پی‌گیری می‌پذیرد.

برای رمز یک‌بارمصرف، `send-token-single.py`. ارسال متن آزاد برای این کار
مناسب نیست؛ قالب باید از قبل تأیید شده باشد.

برای گزارش تحویل، `status-by-user-trace-id.py`، به‌شرطی که هنگام ارسال شناسه
خودتان را فرستاده باشید.

## متدهای نسخه ۳

<div dir="rtl">

| نمونه | متد | کار |
|---|---|---|
| [account-info.py](examples/v3/account-info.py) | `AccountInfo` | اعتبار و خطوط فعال |
| [send.py](examples/v3/send.py) | `Send` | ارسال ساده با `GET` |
| [send-bulk.py](examples/v3/send-bulk.py) | `SendBulk` | یک متن به چند گیرنده، با شناسه پی‌گیری |
| [send-multiple.py](examples/v3/send-multiple.py) | `SendMultiple` | متن جدا برای هر گیرنده |
| [token-list.py](examples/v3/token-list.py) | `TokenList` | فهرست قالب‌ها |
| [send-token-single.py](examples/v3/send-token-single.py) | `SendTokenSingle` | ارسال قالب به یک شماره |
| [send-token-single-get.py](examples/v3/send-token-single-get.py) | `SendTokenSingle` | همان، با `GET` |
| [send-token-single-concat-param.py](examples/v3/send-token-single-concat-param.py) | `SendTokenSingleConcatParam` | مقادیر قالب در رشته `p` با جداکننده نقطه‌ویرگول |
| [send-token-single-concat-param-get.py](examples/v3/send-token-single-concat-param-get.py) | `SendTokenSingleConcatParam` | همان، با `GET` |
| [send-token-multi.py](examples/v3/send-token-multi.py) | `SendTokenMulti` | یک قالب، چند گیرنده |
| [status-by-id.py](examples/v3/status-by-id.py) | `StatusById` | وضعیت با شناسه سامانه |
| [status-by-user-trace-id.py](examples/v3/status-by-user-trace-id.py) | `StatusByUserTraceId` | وضعیت با شناسه خودتان |
| [get-inbox.py](examples/v3/get-inbox.py) | `GetInbox` | پیامک‌های رسیده |

</div>

## متدهای نسخه ۴

پایه نسخه ۴ برابر `https://www.payam-resan.com/uapi/v4` است. فیلدهای بدنه POST و پاسخ،
شامل `apiKey`، `success`، `errorCode`، `error`، `moreInfo` و `result` هستند.
شناسه‌های پیام و پیگیری رشته‌اند و اعتبار و هزینه‌ها به ریال هستند.
همه نمونه‌ها هدر اختیاری `source-app: fsc-python` را می‌فرستند.

برای رمز یک‌بارمصرف بدون قالب اختصاصی، نمونه `send-otp.py` یا `send-voice-otp.py` را بردارید.
نمونه‌های قالب، متغیر اختیاری `PAYAM_RESAN_TEMPLATE_KEY` را می‌خوانند؛ کلید قالب تأییدشده حساب را
از `get-token.py` بگیرید. برای ویرایش یا حذف مخاطبان، متغیر `PAYAM_RESAN_GROUP_ID` و
برای نهایی‌سازی یا گزارش کمپین، متغیر `PAYAM_RESAN_CAMPAIGN_ID` لازم است.
فهرست متغیرها در [فایل نمونه محیط](.env.example) آمده است.

<div dir="rtl">

| نمونه | متد | کار |
|---|---|---|
| نمونه [get-account-info.py](examples/v4/get-account-info.py) | `GetAccountInfo` | اعتبار و خطوط مجاز کلید |
| نمونه [send.py](examples/v4/send.py) | `Send` | ارسال متن مشترک با POST و زمان‌بندی اختیاری |
| نمونه [send-bulk.py](examples/v4/send-bulk.py) | `SendBulk` | ارسال متن مشترک با شناسه پیگیری رشته‌ای هر گیرنده |
| نمونه [send-multiple.py](examples/v4/send-multiple.py) | `SendMultiple` | ارسال متن و خط جدا برای هر گیرنده؛ فقط محیط عملیاتی |
| نمونه [send-otp.py](examples/v4/send-otp.py) | `SendOtp` | ارسال کد ۴ تا ۸ رقمی بدون قالب اختصاصی |
| نمونه [send-voice-otp.py](examples/v4/send-voice-otp.py) | `SendVoiceOtp` | خواندن کد با تماس صوتی |
| نمونه [get-token.py](examples/v4/get-token.py) | `GetToken` | دریافت قالب‌های حساب و وضعیت تأیید |
| نمونه [send-token-single.py](examples/v4/send-token-single.py) | `SendTokenSingle` | ارسال قالب با پارامترهای p1 تا p10 در JSON |
| نمونه [send-token-single-get.py](examples/v4/send-token-single-get.py) | `SendTokenSingle` | ارسال قالب با GET و پارامترهای P1 تا P10 |
| نمونه [send-token-single-concat-param.py](examples/v4/send-token-single-concat-param.py) | `SendTokenSingleConcatParam` | ارسال قالب با رشته p و جداکننده نقطه‌ویرگول |
| نمونه [send-token-single-concat-param-get.py](examples/v4/send-token-single-concat-param-get.py) | `SendTokenSingleConcatParam` | ارسال قالب با GET و رشته P |
| نمونه [send-token-multi.py](examples/v4/send-token-multi.py) | `SendTokenMulti` | ارسال قالب با پارامترها و شناسه پیگیری هر گیرنده |
| نمونه [status-by-id.py](examples/v4/status-by-id.py) | `StatusById` | گزارش تحویل با شناسه‌های رشته‌ای پیام |
| نمونه [status-by-user-trace-id.py](examples/v4/status-by-user-trace-id.py) | `StatusByUserTraceId` | گزارش تحویل با شناسه‌های رشته‌ای خودتان |
| نمونه [get-inbox.py](examples/v4/get-inbox.py) | `GetInbox` | دریافت پیام‌های خوانده‌نشده و ثبت خوانده‌شدن آن‌ها |
| نمونه [phonebook-groups.py](examples/v4/phonebook-groups.py) | `phonebook/groups` | دریافت فهرست گروه‌های دفترچه تلفن |
| نمونه [phonebook-group.py](examples/v4/phonebook-group.py) | `phonebook/group` | ساخت گروه دفترچه تلفن |
| نمونه [phonebook-group-with-contacts.py](examples/v4/phonebook-group-with-contacts.py) | `phonebook/group-with-contacts` | ساخت گروه همراه مخاطبان و بررسی خطاهای ردیف‌ها |
| نمونه [phonebook-contacts.py](examples/v4/phonebook-contacts.py) | `phonebook/contacts` | افزودن یا ویرایش مخاطبان گروه |
| نمونه [phonebook-contacts-remove.py](examples/v4/phonebook-contacts-remove.py) | `phonebook/contacts/remove` | حذف مخاطبان از گروه |
| نمونه [campaign-draft.py](examples/v4/campaign-draft.py) | `campaign/draft` | ساخت پیش‌نویس و برآورد هزینه بدون ارسال |
| نمونه [campaign-draft-finalize.py](examples/v4/campaign-draft-finalize.py) | `campaign/draft/finalize` | نهایی‌سازی پیش‌نویس؛ حفظ پیش‌نویس در صورت خطا |
| نمونه [campaign-submit.py](examples/v4/campaign-submit.py) | `campaign/submit` | ساخت و نهایی‌سازی هم‌زمان؛ حذف پیش‌نویس در صورت خطا |
| نمونه [campaign-get.py](examples/v4/campaign-get.py) | `campaign/get` | دریافت پیشرفت کمپین و هزینه خالص |
| نمونه [campaign-search.py](examples/v4/campaign-search.py) | `campaign/search` | جست‌وجوی کمپین‌ها با صفحه‌بندی |
| نمونه [campaign-recipients.py](examples/v4/campaign-recipients.py) | `campaign/recipients` | دریافت صفحه‌ای گیرندگان پس از آماده‌شدن فهرست |

</div>

پایه محیط آزمایشی نسخه ۴ برابر `https://www.payam-resan.com/uapi/v4/sandbox` است؛
متد `SendMultiple` فقط در محیط عملیاتی ارائه می‌شود. پایه محیط آزمایشی نسخه ۳ برابر
مسیر `/api/V3SandBox` است؛ متد `TokenList` در آن قالب‌های ساختگی برمی‌گرداند و این محیط
هر کلیدی را می‌پذیرد، پس موفقیت در آن اعتبار کلید واقعی را ثابت نمی‌کند.
رفتار شبیه‌ساز نسخه ۳ را به نسخه ۴ تعمیم ندهید.

زمان‌های زمان‌بندی به وقت محلی تهران و بدون `Z` یا offset هستند؛ مقدار `sendTime: null`
یعنی ارسال فوری. برای بررسی هزینه و موارد قابل اصلاح، ابتدا پیش‌نویس کمپین بسازید.
گیرندگان کمپین پس از مقدار درست `recipientsSeeded` آماده‌اند؛ صفحه‌ها از `1` تا `totalPages` هستند.

خواندن صندوق ورودی وضعیت آن را تغییر می‌دهد: نسخه ۳ پیام‌های بازگشتی را برای همیشه حذف می‌کند و
نسخه ۴ آن‌ها را خوانده‌شده در نظر می‌گیرد. پاسخ را بلافاصله ذخیره کنید.
برای بررسی اتصال یا نحو کد، نمونه‌های ارسال، صندوق ورودی، تغییر مخاطبان یا کمپین را اجرا نکنید.

## استفاده در پروژه خودتان

این مخزن یک بسته pip نیست. سه راه دارید.

### ۱. نمونه را کپی کنید

نمونه‌ها عمداً به هیچ چیز این مخزن وابسته نیستند، پس کپی‌کردن فایل داخل پروژه
شما کافی است. متغیرهای محیطی همان نمونه را تعریف کنید؛ روش اجرا در توضیح ابتدای فایل آمده است.

### ۲. فقط شکل درخواست را بردارید

اگر در پروژه‌تان `requests` یا `httpx` دارید، لایه `urllib` نمونه را نبرید. از
هر فایل فقط بدنه درخواست و بررسی پاسخ را بردارید:

```python
import os
import requests

response = requests.post(
    "https://www.payam-resan.com/api/V3/SendBulk",
    json={
        "ApiKey": os.environ["PAYAM_RESAN_API_KEY"],
        "Sender": 30004040,
        "Text": "کد تأیید شما ۱۲۳۴۵۶ است",
        "Recipients": [{"Destination": 9121112222, "UserTraceId": 1001}],
    },
    headers={"source-app": "fsc-python"},
    timeout=30,
).json()

if not response["Success"]:
    raise RuntimeError(f"پیامک ارسال نشد: {response['Error']} (کد {response['ErrorCode']})")
```

### ۳. صبر کنید

یک بسته نصب‌شدنی در برنامه هست و در مخزن جداگانه‌ای منتشر می‌شود.

## نکته‌های اتصال نسخه ۳

**خطای HTTP و موفقیت API را جدا بررسی کنید.** همه عملیات نسخه ۳ و ۴ پاسخ‌های
تعریف‌شده `200`، `429` و `default` دارند. پاسخ `200` هم ممکن است شامل شکست باشد؛
موفقیت را از `Success` در نسخه ۳ و `success` در نسخه ۴ بخوانید. پاسخ غیرموفق HTTP
ممکن است پاکت معمول را نداشته باشد و کتابخانه `urllib` پیش از بررسی JSON، خطای `HTTPError` بدهد.
خطاهای شبکه و مهلت اتصال هم در این اسکریپت‌های دستی مستقیماً بالا می‌آیند؛ هنگام انتقال
نمونه به درخواست وب یا پردازش پس‌زمینه، آن‌ها را مدیریت کنید.

**شماره گیرنده صفر ابتدایی ندارد.** یعنی `9121112222` یا با کد کشور
`989121112222`. شماره‌ای که با `9` یا `989` شروع نشود کد خطای `13` می‌گیرد.

**متن را دوباره encode نکنید.** در `send.py` تابع `urlencode` خودش یک بار این
کار را می‌کند. اگر پیش از آن هم `quote` کنید، پیامک با نویسه‌های `%D8` به گوشی
می‌رسد.

**برای هر گیرنده یک `UserTraceId` یکتا بفرستید.** بعد از یک timeout، این تنها
راه فهمیدن این است که پیامک ثبت شده یا نه.

## امنیت کلید

کلید یک راز است. در مخزن کد، در جاوااسکریپت مرورگر و در بسته اپلیکیشن موبایل
نباید قرار بگیرد. جای آن متغیر محیطی است، همان‌طور که همه نمونه‌ها می‌خوانندش.

اگر کلیدی لو رفت، از پنل یکی تازه بسازید. کلید حذف‌شده برنمی‌گردد.

## ساختار

<div dir="rtl">

| مسیر | چه چیزی دارد |
|---|---|
| نمونه‌های `examples/v3/` | سیزده نمونه مستقل نسخه ۳ |
| نمونه‌های `examples/v4/` | بیست‌وشش نمونه مستقل نسخه ۴ |
| `.env.example` | نمونه متغیرهای محیطی |

</div>

عدد `v3` در مسیر عمدی است. نسخه تازه سرویس یعنی پوشه `examples/v<n>/` تازه، و
پوشه موجود دست‌نخورده می‌ماند.

## مستندات و پشتیبانی

راهنمای کامل وب‌سرویس در [docs.payam-resan.com](https://docs.payam-resan.com)
است. توصیف ماشین‌خوان OpenAPI هم در
[sms-webservice-spec](https://github.com/Mojeshahr/sms-webservice-spec).

سؤال یا خطایی هست؟ [issue باز کنید](https://github.com/Mojeshahr/python-sms-webservice/issues)
یا با [پشتیبانی](https://payam-resan.com) تماس بگیرید.

## مجوز

منتشرشده با مجوز MIT. متن کامل در [`LICENSE`](LICENSE).

<br>
<div align="center">
  <sub>
    <img src=".github/assets/logo.svg" width="16" height="16" alt="" align="top">
    &nbsp;<b>پنل پیامکی پیام رسان - موج شهر</b>&nbsp;
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset=".github/assets/mojeshahr-dark.svg">
      <img src=".github/assets/mojeshahr-light.svg" width="16" height="16" alt="" align="top">
    </picture>
  </sub>
  <br>
  <sub>
    <a href="https://payam-resan.com">payam-resan.com</a>
    &nbsp;·&nbsp;
    <a href="https://mojeshahr.ir">mojeshahr.ir</a>
  </sub>
</div>
