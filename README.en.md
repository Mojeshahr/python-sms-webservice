<div align="center">

<a href="https://payam-resan.com">
  <img src=".github/assets/logo.svg" width="64" height="64" alt="Payam Resan">
</a>

<h1>Python examples for the Payam Resan SMS web service</h1>

Talk to the <a href="https://payam-resan.com"><b>Payam Resan SMS panel</b></a> from Python<br>
One runnable file per API method, with no dependencies

[![API](https://img.shields.io/badge/API-V3-0a7cbd)](https://payam-resan.com)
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

python3 examples/v3/account-info.py
```

Nothing to install and no virtual environment. The examples use only the Python
standard library: `urllib` and `json`.

Start with `account-info.py`. It sends nothing, spends no credit, and if it
answers then both the key and the connection are fine.

## Which method do I want

For sending free text in production, `send-bulk.py`. It keeps the key out of the
URL and takes a tracking id of your own for each recipient.

For a one-time password, `send-token-single.py`. Free text is the wrong tool
here; the template has to be approved in advance.

For delivery reports, `status-by-user-trace-id.py`, as long as you sent your own
id along with the message.

## The methods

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

## Using this in your own project

This is not a pip package. You have three options.

### 1. Copy the example

Every example is deliberately free of any dependency on this repository, so
copying the file into your project is enough. Define the two environment
variables and it runs.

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
    timeout=30,
).json()

if not response["Success"]:
    raise RuntimeError(f"SMS not sent: {response['Error']} (code {response['ErrorCode']})")
```

### 3. Wait

An installable package is planned and will be published in its own repository.

## Four things that will save you time

**Do not read the HTTP status code.** The service answers `200` to everything,
including a wrong key. Decide on the `Success` field. Every example here does.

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
| `examples/v3/` | One self-contained example per service operation |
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
