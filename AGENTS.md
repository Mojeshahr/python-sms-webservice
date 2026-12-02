# Working with this repository

You are looking at runnable Python examples for the **Payam Resan** SMS web
service (`www.payam-resan.com`, APIs V3 and V4), an Iranian SMS provider. Someone is
probably asking you to add SMS to their project.

For new integrations, use `examples/v4/`. The rules below describe V3 unless
stated otherwise; the V4 differences are listed at the end of this guide.

Copy the example that matches the method, adapt it, and keep the rules below.
They are not style preferences — each one is a bug that this service produces if
you ignore it.

## Start here

```bash
export PAYAM_RESAN_API_KEY='123456-XXXXXXXXXXXXXXX'
python3 examples/v3/account-info.py
```

`account-info.py` sends nothing, spends no credit, and answers even on a zero
balance, so run it first to prove the key and the connection work.

Python 3.8 or newer. Standard library only: `urllib.request` and `json`, never
`requests` or `httpx`. The moment a `pip install` is needed, the example stops
being an example and becomes a project.

If the user's project already has `requests`, keep the payload and the `Success`
check and replace only the transport:

```python
response = requests.post(url, json=payload, timeout=30).json()
```

## Rule 1: `Success`, never the HTTP status

All 13 V3 operations document `200`, `429` and `default` responses. A non-2xx
response may not have the normal envelope. HTTP `200` can contain `Success: false`.

```python
with urllib.request.urlopen(request, timeout=30) as answer:
    response = json.load(answer)

if not response["Success"]:
    raise SystemExit(f"ناموفق. کد {response['ErrorCode']}: {response['Error']}")

for message in response["Result"]:
    print(f"{message['UserTraceId']} => شناسه {message['Id']}")
```

`ErrorCode` is only meaningful when `Success` is false.

## Rule 2: `urllib` raises before you ever reach that check

This is the Python-specific trap, and the examples deliberately do not hide it:
there is no `try`/`except` anywhere in this repository. A non-2xx response
raises `HTTPError`, and a stalled connection raises `URLError` or
`socket.timeout` — both *before* the `Success` line runs.

That is fine for a script you run by hand. It is not fine in a web request or a
worker. When you copy an example into real code, wrap it:

```python
from urllib.error import HTTPError, URLError

try:
    with urllib.request.urlopen(request, timeout=30) as answer:
        response = json.load(answer)
except HTTPError as error:          # wrong URL, or the service is unwell
    ...
except URLError as error:           # DNS, TLS, timeout — outcome unknown
    ...
```

Keep the two apart from a `Success: false`. A `URLError` means you do not know
whether the message was sent — see Rule 6 before retrying.

## Rule 3: `ensure_ascii=False`, and the charset header

Keep both settings when sending Persian JSON text:

```python
data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
headers={"Content-Type": "application/json; charset=utf-8"},
```

Drop `ensure_ascii=False` and the text goes out as `\uXXXX` escapes.

Every example also sends the optional `source-app: fsc-python` header to identify
this integration. It does not replace the API key.

One more `urllib` quirk worth knowing: the request is a POST only because `data`
is not `None`. Remove the body and it silently becomes a GET.

For the query string, `urlencode` encodes exactly once. Call `quote` on the text
beforehand as well and the message arrives full of `%D8`.

## Rule 4: the key never leaves the server

`os.environ["PAYAM_RESAN_API_KEY"]` — subscript, not `.get()`, so a missing
variable fails loudly instead of sending an empty key and getting a confusing
invalid-key error back.

Never write it into source, and never let it reach a browser. If the user's code
is a Django or Flask view called from JavaScript, this repository is the right
half of the design and the front end must call **their** endpoint.

Avoid `send.py`, `send-token-single-get.py` and
`send-token-single-concat-param-get.py` in production. Those are the
`GET` methods, where the key sits in the URL and lands in the web server log and
the `Referer` header.

## Rule 5: pick the right method

| The user wants | Use | File |
|---|---|---|
| one text to many people | `SendBulk` | `send-bulk.py` |
| a different text per person | `SendMultiple` | `send-multiple.py` |
| a template with semicolon parameters | `SendTokenSingleConcatParam` | `send-token-single-concat-param` example |
| a one-time password or code | `SendTokenSingle` | `send-token-single.py` |
| a template to many people | `SendTokenMulti` | `send-token-multi.py` |
| delivery status | `StatusByUserTraceId` | `status-by-user-trace-id.py` |
| balance and sender lines | `AccountInfo` | `account-info.py` |

**A one-time password goes through a template**, not free text — that is the
usual route for OTP, and the template fixes the sender line, which is why
`SendTokenSingle` takes no `Sender`. `token-list.py` lists the account's
templates; `Status` `2` means approved and sendable, `1` awaiting review, `3`
rejected.

## Rule 6: phone numbers, the 99 cap, and `UserTraceId`

The service wants `9121112222` or `989121112222`. Users type `09121112222` or
`+989121112222`. Normalise before sending, or you get error `13`. Ninety-nine
recipients per request is the ceiling for `SendBulk`, `SendMultiple` and
`SendTokenMulti`.

Always send a `UserTraceId` — the user's own database id. After a timeout or
error `100`, resending blind may send twice; `StatusByUserTraceId` is the only
safe way to learn whether the message was registered. `StatusCode == 8` there
means the id is not in the account, so it is safe to send again.

`SendTokenSingle` and `SendTokenSingleConcatParam` are exceptions: they have no
such input, so their `UserTraceId` comes back null. If a trace id is needed for
an OTP, use `SendTokenMulti` with a single recipient.

## Rule 7: know which errors are worth retrying

These never succeed on retry — fix the cause; retrying only burns the rate limit
until the account hits error `20`:

`1`, `2`, `3`, `6`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `19`

`19` is an empty balance; `10` means the caller's IP is not on the account's
allowlist. Treat any unknown code the way you treat `100`: unclear outcome,
check with `StatusByUserTraceId` before resending.

## Rule 8: delivery status is a poll, not a callback

Status codes `0`, `1`, `2`, `3` and `10` mean still in flight — query again
later, and not more often than every few minutes or you will hit error `20`.
Everything else is final. Branch on `StatusCode`, never on the `Status` text,
which is Persian prose meant for humans and can change.

## Rule 9: `GetInbox` consumes what it returns

Each `GetInbox` call retrieves the current entire inbox and permanently removes the returned messages. A later call cannot retrieve them again. Never call it from a view:
every request consumes unread messages permanently. It belongs in a Celery beat
task or a cron job that writes straight to the database.

The sender field is called `Form`, not `From`. That is the service's spelling,
not a typo in the example.

## Testing without spending credit

Replace `V3` with `V3SandBox` in the URL. No message is sent and no credit is
spent. `TokenList` returns mock templates in the sandbox; use production for the
account's real templates. HTTP errors raise `HTTPError` before the `Success` check.

The sandbox is a simulator, not a mirror of the account: credit is always
`1234567`, sender lines are invented, and **it accepts any key**. Success there
proves nothing about the user's real key.

## V4 differences

Start with `examples/v4/get-account-info.py`. The production base URL is
`https://www.payam-resan.com/uapi/v4`; the sandbox base is
`https://www.payam-resan.com/uapi/v4/sandbox`. `SendMultiple` is production-only.
Do not assume the V3 sandbox's mock values or acceptance of any key applies to V4.

- POST credentials and response fields use `apiKey`, `success`, `errorCode`,
  `error`, `moreInfo` and `result`. Print `moreInfo` when supplied on failure.
- GET template credentials use `ApiKey`, `TemplateKey` and `Destination`; the
  parameters are `P1` through `P10` or `P`. POST uses `p1` through `p10` or `p`.
- `Send` is POST with recipient objects, like `SendBulk`; it is not the V3 GET.
- Message, tracking, group and campaign IDs are strings. Keep them as strings.
  Credit and costs are in rials. Do not copy V3's 99-recipient cap into V4.
- `GetToken` lists templates; it does not issue login tokens. It returns `key`,
  `textTemplate` and `status`, including status `4` for permanent rejection.
- `SendOtp` and `SendVoiceOtp` send a 4–8 digit code without a custom template.
  API error `20` is the OTP quota; HTTP `429` is a separate rate limit.
- `GetInbox` marks returned messages as read. Save them immediately; its sender
  field is `from`, rather than the V3 spelling `Form`.
- `sendTime` and campaign date filters use Tehran local time without `Z` or an
  offset, such as `2026-01-01T10:00:00`. `sendTime: null` means immediate sending.
- `campaign/draft` estimates cost without sending. Use `campaign/draft/finalize`
  to submit that draft; errors preserve it. `campaign/submit` creates and finalizes together,
  deleting its draft on error. Keep these examples separate from connectivity tests.
- Get campaign recipients after `recipientsSeeded` is true. Pages start at `1`
  and end at `totalPages`; campaign recipient statuses differ from delivery codes.

The V4 template examples optionally read `PAYAM_RESAN_TEMPLATE_KEY`, with
`verifycode` as the sample default. Contact updates and removals require
`PAYAM_RESAN_GROUP_ID`; campaign finalization and reports require
`PAYAM_RESAN_CAMPAIGN_ID`. All are documented in `.env.example`.

## Where the authoritative answers are

- Method reference and error tables: <https://docs.payam-resan.com>
- Machine-readable OpenAPI: <https://github.com/Mojeshahr/sms-webservice-spec>

An installable package is planned and will be published in its own repository.

If the spec and these examples ever disagree, the spec wins — report it as a bug
rather than guessing.
