<div align="center">

<a href="https://payam-resan.com">
  <img src=".github/assets/logo.svg" width="64" height="64" alt="Payam Resan">
</a>

<h1>Python examples for the Payam Resan SMS web service</h1>

Talk to the <a href="https://payam-resan.com"><b>Payam Resan SMS panel</b></a> from Python<br>
One runnable file per API method, with no dependencies

[![API](https://img.shields.io/badge/API-V3%20%7C%20V4-0a7cbd)](https://payam-resan.com)
[![Python](https://img.shields.io/badge/Python-3.8%2B-3776ab)](https://python.org)
[![Dependencies](https://img.shields.io/badge/dependencies-none-2ea44f)](#quick-start)
[![License](https://img.shields.io/badge/license-MIT-6e7781)](LICENSE)

<a href="README.md">فارسی</a> · <b>English</b>

</div>

<sub>Looking for another language? The same examples exist for the others at
[github.com/Mojeshahr](https://github.com/Mojeshahr).</sub>

---

## Quick start

```bash
git clone https://github.com/Mojeshahr/python-sms-webservice.git
cd python-sms-webservice

export PAYAM_RESAN_API_KEY='123456-XXXXXXXXXXXXXXX'
export PAYAM_RESAN_SENDER='30004040'

python3 examples/v4/get-account-info.py
```

Nothing to install and no virtual environment. The examples use only the Python
standard library: `urllib` and `json`.

Start with [get-account-info.py](examples/v4/get-account-info.py) for V4.
It sends no messages. For an existing V3 integration, use
[account-info.py](examples/v3/account-info.py), which also works with zero credit.
The examples read environment variables directly; they do not load `.env` files.

## Which method do I want

For V3, use the methods below. For new V4 integrations, see the V4 section.

For sending free text in production, `send-bulk.py`. It keeps the key out of the
URL and takes a tracking id of your own for each recipient.

For a one-time password, `send-token-single.py`. Free text is the wrong tool
here; the template has to be approved in advance.

For delivery reports, `status-by-user-trace-id.py`, as long as you sent your own
id along with the message.

## V3 methods

| Example | Method | What it does |
|---|---|---|
| [account-info.py](examples/v3/account-info.py) | `AccountInfo` | Credit and active lines |
| [send.py](examples/v3/send.py) | `Send` | Simple send over `GET` |
| [send-bulk.py](examples/v3/send-bulk.py) | `SendBulk` | One text to many recipients, with tracking ids |
| [send-multiple.py](examples/v3/send-multiple.py) | `SendMultiple` | A separate text per recipient |
| [token-list.py](examples/v3/token-list.py) | `TokenList` | The account's templates |
| [send-token-single.py](examples/v3/send-token-single.py) | `SendTokenSingle` | Send a template to one number |
| [send-token-single-get.py](examples/v3/send-token-single-get.py) | `SendTokenSingle` | The same, over `GET` |
| [send-token-single-concat-param.py](examples/v3/send-token-single-concat-param.py) | `SendTokenSingleConcatParam` | Template values in one semicolon-separated `p` string |
| [send-token-single-concat-param-get.py](examples/v3/send-token-single-concat-param-get.py) | `SendTokenSingleConcatParam` | The same, over `GET` |
| [send-token-multi.py](examples/v3/send-token-multi.py) | `SendTokenMulti` | One template, many recipients |
| [status-by-id.py](examples/v3/status-by-id.py) | `StatusById` | Status by the service's id |
| [status-by-user-trace-id.py](examples/v3/status-by-user-trace-id.py) | `StatusByUserTraceId` | Status by your own id |
| [get-inbox.py](examples/v3/get-inbox.py) | `GetInbox` | Messages people sent to your lines |

## V4 methods

V4 uses `https://www.payam-resan.com/uapi/v4`. POST bodies and responses use
`apiKey`, `success`, `errorCode`, `error`, `moreInfo` and `result`. Message and
tracking IDs are strings, and credit and costs are in rials. Every example
sends the optional `source-app: fsc-python` header.

For OTP without a custom template, use `send-otp.py` or `send-voice-otp.py`.
The template examples optionally read `PAYAM_RESAN_TEMPLATE_KEY`; use
`get-token.py` to find the account's approved template key. Contact updates and
removals read `PAYAM_RESAN_GROUP_ID`; campaign finalization and reports read
`PAYAM_RESAN_CAMPAIGN_ID`. See [.env.example](.env.example) for the variables.

| Example | Method | What it does |
|---|---|---|
| [get-account-info.py](examples/v4/get-account-info.py) | `GetAccountInfo` | Credit and permitted sender lines |
| [send.py](examples/v4/send.py) | `Send` | Shared text, recipient objects and optional scheduling over POST |
| [send-bulk.py](examples/v4/send-bulk.py) | `SendBulk` | Shared text and a string tracking ID per recipient |
| [send-multiple.py](examples/v4/send-multiple.py) | `SendMultiple` | Separate text and sender per recipient; production only |
| [send-otp.py](examples/v4/send-otp.py) | `SendOtp` | A 4–8 digit code without a custom template |
| [send-voice-otp.py](examples/v4/send-voice-otp.py) | `SendVoiceOtp` | Read a code by voice call |
| [get-token.py](examples/v4/get-token.py) | `GetToken` | List account templates and approval states |
| [send-token-single.py](examples/v4/send-token-single.py) | `SendTokenSingle` | Send a template with JSON p1 through p10 |
| [send-token-single-get.py](examples/v4/send-token-single-get.py) | `SendTokenSingle` | GET variant with P1 through P10 |
| [send-token-single-concat-param.py](examples/v4/send-token-single-concat-param.py) | `SendTokenSingleConcatParam` | Send a template with a semicolon-separated p string |
| [send-token-single-concat-param-get.py](examples/v4/send-token-single-concat-param-get.py) | `SendTokenSingleConcatParam` | GET variant with a P string |
| [send-token-multi.py](examples/v4/send-token-multi.py) | `SendTokenMulti` | Template parameters and string tracking IDs per recipient |
| [status-by-id.py](examples/v4/status-by-id.py) | `StatusById` | Delivery status by string message IDs |
| [status-by-user-trace-id.py](examples/v4/status-by-user-trace-id.py) | `StatusByUserTraceId` | Delivery status by your string tracking IDs |
| [get-inbox.py](examples/v4/get-inbox.py) | `GetInbox` | Read unread messages and mark them as read |
| [phonebook-groups.py](examples/v4/phonebook-groups.py) | `phonebook/groups` | List contact groups |
| [phonebook-group.py](examples/v4/phonebook-group.py) | `phonebook/group` | Create a contact group |
| [phonebook-group-with-contacts.py](examples/v4/phonebook-group-with-contacts.py) | `phonebook/group-with-contacts` | Create a group with contacts and inspect row errors |
| [phonebook-contacts.py](examples/v4/phonebook-contacts.py) | `phonebook/contacts` | Add or update contacts in a group |
| [phonebook-contacts-remove.py](examples/v4/phonebook-contacts-remove.py) | `phonebook/contacts/remove` | Remove contacts from a group |
| [campaign-draft.py](examples/v4/campaign-draft.py) | `campaign/draft` | Create a draft and estimate cost without sending |
| [campaign-draft-finalize.py](examples/v4/campaign-draft-finalize.py) | `campaign/draft/finalize` | Finalize a draft; errors preserve it |
| [campaign-submit.py](examples/v4/campaign-submit.py) | `campaign/submit` | Create and finalize together; errors remove the draft |
| [campaign-get.py](examples/v4/campaign-get.py) | `campaign/get` | Campaign progress and net cost |
| [campaign-search.py](examples/v4/campaign-search.py) | `campaign/search` | Search campaigns with pagination |
| [campaign-recipients.py](examples/v4/campaign-recipients.py) | `campaign/recipients` | Paged recipients after recipientsSeeded is true |

The sandbox base is `https://www.payam-resan.com/uapi/v4/sandbox`;
`SendMultiple` is production-only. V3 uses `/api/V3SandBox`, where `TokenList`
returns mock templates. The V3 sandbox accepts any key, so success there does not
verify a real account key. Do not assume those V3 simulator behaviors apply to V4.

Scheduled times use Tehran local time without `Z` or an offset; `sendTime: null`
means immediate sending. Create a campaign draft to inspect cost and issues
before finalization. Get campaign recipients only after `recipientsSeeded` is
true; pages start at `1` and end at `totalPages`.

Inbox reads change unread state: V3 permanently removes returned messages and
V4 marks them as read. Save the response immediately. Connectivity and syntax
checks should not run send, inbox, contact-changing or campaign examples.

## Using this in your own project

This is not a pip package. You have three options.

### 1. Copy the example

Every example is deliberately free of any dependency on this repository, so
copying the file into your project is enough. Define the environment variables
read by that example; its docstring shows how to run it.

### 2. Take only the request shape

If your project already has `requests` or `httpx`, leave the `urllib` layer
behind and copy just the request body and the response check:

```python
import os
import requests

response = requests.post(
    "https://www.payam-resan.com/api/V3/SendBulk",
    json={
        "ApiKey": os.environ["PAYAM_RESAN_API_KEY"],
        "Sender": 30004040,
        "Text": "Your verification code is 123456",
        "Recipients": [{"Destination": 9121112222, "UserTraceId": 1001}],
    },
    headers={"source-app": "fsc-python"},
    timeout=30,
).json()

if not response["Success"]:
    raise RuntimeError(f"SMS not sent: {response['Error']} (code {response['ErrorCode']})")
```

### 3. Wait

An installable package is planned and will be published in its own repository.

## V3 integration notes

**Check API success after handling HTTP errors.** All V3 and V4 operations
document `200`, `429` and `default` responses. HTTP `200` may still contain
`Success: false` in V3 or `success: false` in V4. Non-2xx responses may lack the
normal envelope; `urllib` raises `HTTPError` before the JSON check. Network errors
and timeouts also propagate in these hand-run scripts. Handle them when copying
an example into a web request or worker.

**Recipient numbers carry no leading zero.** Use `9121112222`, or
`989121112222` with the country code. A number that does not start with `9` or
`989` returns error code `13`.

**Do not encode the text twice.** In `send.py`, `urlencode` already does it
once. Quote it yourself beforehand and the message arrives full of `%D8`.

**Send a unique `UserTraceId` per recipient.** After a timeout it is the only
way to learn whether the message was registered.

## Key safety

The key is a secret. It does not belong in a code repository, in browser
JavaScript, or in a mobile app bundle. It belongs in an environment variable,
which is where every example here reads it from.

If a key leaks, issue a new one from the panel. A deleted key never comes back.

## Layout

| Path | What it holds |
|---|---|
| `examples/v3/` | 13 self-contained V3 examples |
| `examples/v4/` | 26 self-contained V4 examples |
| `.env.example` | The environment variables the examples read |

The `v3` in the path is deliberate. A new service version means a new
`examples/v<n>/`, with the existing folder left alone.

## Documentation and support

The full guide to the web service is at
[docs.payam-resan.com](https://docs.payam-resan.com), and the machine-readable
OpenAPI description is in
[sms-webservice-spec](https://github.com/Mojeshahr/sms-webservice-spec).

Question or bug? [Open an issue](https://github.com/Mojeshahr/python-sms-webservice/issues)
or contact [support](https://payam-resan.com).

## License

Released under the MIT license. Full text in [`LICENSE`](LICENSE).

<br>
<div align="center">
  <sub>
    <img src=".github/assets/logo.svg" width="16" height="16" alt="" align="top">
    &nbsp;<b>Payam Resan SMS Panel - Moje Shahr</b>&nbsp;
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
