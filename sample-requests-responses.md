# OpenAI API Lab · Sample requests and responses

This log pairs Postman requests with observed results. Each entry records what changed, what was expected and how the result was verified.

## Test runs

| Run | Scenario | HTTP | Verdict | Time |
| --- | --- | --- | --- | --- |
| [002](#run-002) | List accessible models | 200 | REVIEW | 672 ms |
| [003](#run-003) | List accessible models | 401 | FAIL | 129 ms |
| [004](#run-004) | List accessible models | 401 | FAIL | 128 ms |

<a id="run-002"></a>

## 002 — List accessible models

**Run** · ~2026-12-17T17:32:12.772Z · OpenAI Sandbox · OpenAI API Lab / 00 Smoke tests / List accessible models  
**Goal** · Retrieve models available on given API key 
**Expected** · HTTP 200 and an array of accessible models

| Variable | Effective value |
| --- | --- |
| model | — |
| prompt | — |
| expected_status | 2xx |

### Request

`GET https://api.openai.com/v1/models`

```json
"[non-JSON body omitted]"
```

### Response

HTTP 200 · 672 ms · 1.51 KB · Filtered  
Tokens (input / output / total) · — / — / —

```text
{
  "object": "list",
  "data": [
    {
      "id": "gpt-audio-mini",
      "object": "model",
      "created": 1759512027,
      "owned_by": "system",
      "shutdown_date": "2027-01-20"
    },
    {
      "id": "gpt-4o-mini-tts-2025-03-20",
      "object": "model",
      "created": 1765610731,
      "owned_by": "system",
      "shutdown_date": "2027-01-06"
    },
    {
      "id": "gpt-5.2",
      "object": "model",
      "created": 1765313051,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-4.1-mini-2025-04-14",
      "object": "model",
      "created": 1744317547,
      "owned_by": "system",
      "shutdown_date": "2027-01-14"
    },
    {
      "id": "gpt-4.1-2025-04-14",
      "object": "model",
      "created": 1744315746,
      "owned_by": "system",
      "shutdown_date": "2027-01-14"
    },
    {
      "id": "gpt-4o-mini-2024-07-18",
      "object": "model",
      "created": 1721172717,
      "owned_by": "system",
      "shutdown_date": "2027-01-14"
    },
    {
      "id": "gpt-5.4-nano-2026-03-17",
      "object": "model",
      "created": 1773450837,
      "owned_by": "system",
      "shutdown_date": "2027-04-01"
    },
    {
      "id": "gpt-4o-transcribe",
      "object": "model",
      "created": 1742068463,
      "owned_by": "system",
      "shutdown_date": "2027-02-26"
    },
    {
      "id": "gpt-image-2.5-flare",
      "object": "model",
      "created": 1788563147,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-6.1-sol",
      "object": "model",
      "created": 1790552874,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-6.2-sol-healthcare",
      "object": "model",
      "created": 1793642076,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-6.3-astra",
      "object": "model",
      "created": 1796595975,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-realtime-2.1-mini",
      "object": "model",
      "created": 1782254706,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "tts-1",
      "object": "model",
      "created": 1681940951,
      "owned_by": "openai-internal",
      "shutdown_date": "2027-01-06"
    },
    {
      "id": "omni-moderation-2024-09-26",
      "object": "model",
      "created": 1732734466,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-realtime-2025-08-28",
      "object": "model",
      "created": 1756271773,
      "owned_by": "system",
      "shutdown_date": "2027-01-20"
    },
    {
      "id": "gpt-5.4-2026-03-05",
      "object": "model",
      "created": 1772654062,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-live-transcribe",
      "object": "model",
      "created": 1785168034,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-5.6-luna",
      "object": "model",
      "created": 1782228658,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-image-2.5-sunburst-2026-09-08",
      "object": "model",
      "created": 1788851010,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-image-2.6-flare",
      "object": "model",
      "created": 1793222647,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-4o-2024-11-20",
      "object": "model",
      "created": 1739331543,
      "owned_by": "system",
      "shutdown_date": "2027-01-14"
    },
    {
      "id": "omni-moderation-latest",
      "object": "model",
      "created": 1731689265,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-realtime",
      "object": "model",
      "created": 1756271701,
      "owned_by": "system",
      "shutdown_date": "2027-01-20"
    },
    {
      "id": "tts-1-hd",
      "object": "model",
      "created": 1699046015,
      "owned_by": "system",
      "shutdown_date": "2027-01-06"
    },
    {
      "id": "gpt-realtime-1.5",
      "object": "model",
      "created": 1771461469,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-realtime-2",
      "object": "model",
      "created": 1778006032,
      "owned_by": "system",
      "shutdown_date": "2027-06-01"
    },
    {
      "id": "gpt-5-search-api",
      "object": "model",
      "created": 1759514629,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-5.5-2026-04-23",
      "object": "model",
      "created": 1776839241,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-5.1",
      "object": "model",
      "created": 1762800673,
      "owned_by": "system",
      "shutdown_date": "2027-04-01"
    },
    {
      "id": "whisper-1",
      "object": "model",
      "created": 1677532384,
      "owned_by": "openai-internal",
      "shutdown_date": "2027-02-26"
    },
    {
      "id": "gpt-5.4-mini",
      "object": "model",
      "created": 1773451123,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-realtime-whisper",
      "object": "model",
      "created": 1778012060,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-5.2-pro",
      "object": "model",
      "created": 1765343983,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-live-1",
      "object": "model",
      "created": 1788889407,
      "owned_by": "system",
      "shutdown_date": "2027-06-01"
    },
    {
      "id": "gpt-image-2.6-sunburst",
      "object": "model",
      "created": 1793222670,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-5.2-2025-12-11",
      "object": "model",
      "created": 1765313028,
      "owned_by": "system",
      "shutdown_date": null
    },
    {
      "id": "gpt-4.1-mini",
      "object": "mod
… [excerpt]
```

**Verdict** · PASS  
**Evidence** · Received expected list of available models. No token generation for this request as per documentation  
**Follow-up** · Use accessible models in further API calls (i.e. Response collection)

---

<a id="run-003"></a>

## 003 — List accessible models

**Run** · ~2026-12-17T18:16:02.428Z · OpenAI Sandbox · OpenAI API Lab / 00 Smoke tests / List accessible models  
**Goal** · Simulate incorrect API key response  
**Expected** · HTTP 401 to indicate incorrect credentials

| Variable | Effective value |
| --- | --- |
| model | — |
| prompt | — |
| expected_status | 2xx |

### Request

`GET https://api.openai.com/v1/models`

```json
"[non-JSON body omitted]"
```

### Response

HTTP 401 · 129 ms · 0.24 KB · Filtered  
Tokens (input / output / total) · — / — / —

```json
{
  "error": {
    "message": "Incorrect API key provided: 12345667890. You can find your API key at https://platform.openai.com/account/api-keys.",
    "type": "invalid_request_error",
    "param": null,
    "code": "invalid_api_key"
  }
}
```

**Verdict** · PASS  
**Evidence** · HTTP status and response indicated an incorrect API key was used, no list of models returned 
**Follow-up** · Fix API key to get list of models

---

<a id="run-004"></a>

## 004 — List accessible models

**Run** · ~2026-12-17T18:19:43.116Z · OpenAI Sandbox · OpenAI API Lab / 00 Smoke tests / List accessible models  
**Goal** · _Add scenario_  
**Expected** · HTTP 2xx · _Add output condition_

| Variable | Effective value |
| --- | --- |
| model | — |
| prompt | — |
| expected_status | 2xx |

### Request

`GET https://api.openai.com/v1/models`

```json
"[non-JSON body omitted]"
```

### Response

HTTP 401 · 128 ms · 0.15 KB · Filtered  
Tokens (input / output / total) · — / — / —

```json
{
  "error": {
    "message": "Missing [removed] in header",
    "type": "invalid_request_error",
    "param": null,
    "code": null
  }
}
```

**Verdict** · FAIL  
**Evidence** · HTTP status did not match expectation. _Review content and Postman tests._  
**Follow-up** · _Add notes_

---

## Adding a run

Copy the template below above this section, assign a unique number and add a row to the index. Replace the illustrative entry when you have a real run. Use the same number for any linked screenshots or fixtures.

- Record effective variable values at send time. For chained calls, use consistent aliases such as `resp_example_001` and link to the earlier run.
- Copy timing and HTTP status from Postman. For streaming, record time to first text and total time separately if measured. For images or audio, record format and size instead of pasting binary or Base64 data.
- For an intentional error, set `expected_status` to the target code, check the error details and clear the override afterwards. A matching error can be a passing test.
- Before publishing, remove credentials, cookies, identifying headers, real IDs, private prompts, customer data and signed URLs from both sides of the exchange. Keep original request IDs privately for troubleshooting.

## Template

````markdown
## 002 — Short scenario name

**Run** · YYYY-MM-DD HH:MM UTC · Environment · Collection folder / request name  
**Goal** · What behaviour or reported problem is being tested?  
**Expected** · HTTP status and a specific output or error condition

| Variable | Effective value |
| --- | --- |
| model | … |
| prompt | … |
| expected_status | … |

### Request

`METHOD https://api.openai.com/v1/…` · Include relevant query parameters and safe headers

```json
{}
```

### Response

HTTP … · … ms · … KB · Full / excerpt  
Tokens (if reported) · … input / … output / … total

```json
{}
```

**Verdict** · PASS / FAIL / BLOCKED  
**Evidence** · Which assertions passed or failed? What did the response actually contain?  
**Follow-up** · Change one variable, describe the fix or link to a retest.
````
