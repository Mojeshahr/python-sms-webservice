# Contributing

Maintainer notes for this repository: the rules that keep the examples
consistent with the other language repositories and with the documentation site.

If you came here to integrate the service into your own project, read
`AGENTS.md` instead. This file is about changing the examples, not using them.

## Rule one: no dependencies

An example runs with a stock Python and nothing else: `urllib.request` and
`json`, never `requests` or `httpx`. A reader copies the file into their project
and it works. The moment a `pip install` is needed, the example stops being an
example and becomes a project.

The same rule rules out helpers from this repository. There is no shared client
module here and there should not be one: a function defined in `utils/` means
nothing to somebody reading the file on the documentation site.

## Rule two: the examples are the documentation

Each file carries `# docs:start` and `# docs:end`. The region between them is
lifted verbatim into the method's page on docs.payam-resan.com, so it is read by
people who have never seen this repository.

Two consequences:

- **Full-line comments are stripped** when the region is lifted. Anything the
  reader must see has to be code. The `Success` check is an `if`, not a note.
- The file name matches the reference page slug exactly: `send-bulk.py`,
  `status-by-user-trace-id.py`. A path with two variants gets two files, the
  plain name for `POST` and a `-get` suffix for `GET`.

The full contract lives in the `handbook` repository, section `docs-site`, file
`code-samples.md`.

## Rule three: check Success, never the status code

All V3 and V4 operations document `200`, `429` and `default` responses. A non-2xx
response may not have the normal envelope. HTTP `200` still requires checking
`Success` in V3 or `success` in V4.

```python
if not response["Success"]:
    raise SystemExit(f"ناموفق. کد {response['ErrorCode']}: {response['Error']}")
```

For V4, also print `moreInfo` when present on failure. Keep the existing
`urllib.request` transport, UTF-8 JSON encoding and 30-second timeout. Every
request, including GET, sends `source-app: fsc-python` as an HTTP header.

V4 field casing, string IDs, date formats and sandbox support come from the V4
specification. Use the adjacent PHP examples as the implementation baseline;
do not carry V3 limits or retry policies into V4 without V4 documentation.

## Rule four: a version is a folder

A new service version means a new `examples/v<n>/`. No file inside an existing
version folder is moved or renamed; older versions still have users.

## Secrets

The key comes from `PAYAM_RESAN_API_KEY` in the environment. No key, no real
phone number and no customer name goes into a file here, not even a dead one.
Example numbers are `9121112222` upward and the example key is
`123456-XXXXXXXXXXXXXXX`.

## Layout

| Path | What it holds |
|---|---|
| `examples/v3/` | one self-contained file per service operation |
| `examples/v4/` | one self-contained file per V4 operation, including GET variants |
| `.env.example` | the environment variables the examples read |

## Before every commit

```bash
python3 -m compileall -q examples
```

Check editor diagnostics and verify request fields and response handling against
the corresponding version's specification. Offline response fixtures do not
prove live service behavior. Do not run send, inbox, campaign or contact-changing
examples against production merely to check syntax.

## Git

Semantic messages, `type(scope): subject`, with no explanatory body and no
attribution trailer. Commits here are authored as Payam Resan.
