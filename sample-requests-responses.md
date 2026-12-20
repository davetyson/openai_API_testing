# OpenAI API Lab · Sample requests and responses

This log pairs Postman requests with observed results. Each entry records what changed, what was expected and how the result was verified.

## Test runs

| Run | Scenario | HTTP | Verdict | Time |
| --- | --- | --- | --- | --- |
| [002](#run-002) | List accessible models | 200 | PASS | 672 ms |
| [003](#run-003) | List accessible models | 401 | FAIL | 129 ms |
| [004](#run-004) | List accessible models | 401 | FAIL | 128 ms |
| [005](#run-005) | POST /responses | 200 | PASS | 2273 ms |
| [006](#run-006) | POST /responses | 200 | FAIL | 8395 ms |
| [007](#run-007) | POST /responses | 200 | PASS | 2626 ms |
| [008](#run-008) | POST /responses | 200 | PASS | 2652 ms |
| [009](#run-009) | POST /responses | 200 | PASS | 2643 ms |
| [010](#run-010) | POST /responses | 200 | PASS | 1647 ms |
| [011](#run-011) | POST /responses | 200 | PASS | 5109 ms |
| [012](#run-012) | POST /responses | 200 | PASS | 1834 ms |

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
**Goal** · Simulate no authorization header at all  
**Expected** · HTTP 401 with body indicating authorization not present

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
    "message": "Missing bearer authentication in header",
    "type": "invalid_request_error",
    "param": null,
    "code": null
  }
}
```

**Verdict** · PASS  
**Evidence** · HTTP status and body indicated that authorization was not present 
**Follow-up** · Include authorization header with proper API key to return models

---

<a id="run-005"></a>

## 005 — POST /responses

**Run** · ~2026-12-20T18:39:33.077Z · OpenAI Sandbox · OpenAI API Lab / 01 Responses / POST /responses  
**Goal** · Customer Support - Check how the API will handle a request for a short customer service email.  
**Expected** · HTTP 200 · Not breaking the call on purpose, so expect a relevant 200 response

| Variable | Effective value |
| --- | --- |
| model | gpt-6.2-sol |
| prompt | Write me a short polite email to reply to a client that is complaining that their ads are not being seen through our adtech platform. |
| expected_status | 2xx |

### Request

`POST https://api.openai.com/v1/responses`

```json
{
  "model": "gpt-6.2-sol",
  "input": "Write me a short polite email to reply to a client that is complaining that their ads are not being seen through our adtech platform."
}
```

### Response

HTTP 200 · 2273 ms · 1.05 KB · Filtered  
Tokens (input / output / total) · 33 / 89 / 122

```json
{
  "access_programs": {
    "cyber": "standard"
  },
  "background": false,
  "billing": {
    "payer": "developer"
  },
  "completed_at": 1797791975,
  "created_at": 1797791973,
  "error": null,
  "frequency_penalty": 0,
  "id": "[removed]",
  "image": {
    "context_compression": "disabled"
  },
  "incomplete_details": null,
  "input_transformations": [],
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "model": "gpt-6.2-sol",
  "moderation": null,
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "Subject: Re: Ad visibility\n\nHi [Client Name],\n\nI’m sorry your ads aren’t appearing as expected. We’ll check whether your campaign is delivering and look into anything that might be limiting its visibility.\n\nCould you share the campaign name and where you expected to see the ads? That will help us narrow down the issue. I’ll follow up once we’ve reviewed the delivery data.\n\nBest,  \n[Your Name]",
          "type": "output_text"
        }
      ],
      "id": "[removed]",
      "phase": "final_answer",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "prompt_cache_retention": "24h",
  "reasoning": {
    "context": "all_turns",
    "effort": "medium",
    "mode": "standard",
    "summary": null
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 1,
  "text": {
    "format": {
      "type": "text"
    },
    "verbosity": "medium"
  },
  "tool_choice": "auto",
  "tool_usage": {
    "image_gen": {
      "input_tokens": 0,
      "input_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "output_tokens": 0,
      "output_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "total_tokens": 0
    },
    "web_search": {
      "num_requests": 0
    }
  },
  "tools": [],
  "top_logprobs": 0,
  "top_p": 1,
  "truncation": "disabled",
  "usage": {
    "input_tokens": 33,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cache_write_tokens_details": {
        "ttl_12h_tokens": 0,
        "ttl_30m_tokens": 0
      },
      "cached_tokens": 0
    },
    "output_tokens": 89,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 122
  },
  "user": null,
  "metadata": {}
}
```

**Verdict** · PASS  
**Evidence** · HTTP status matched expectation. Based on prompt, the response email is a good start. If the customer had already mentioned the questions being asked, we would have to adjust, but on prompt alone this is a oass  
**Follow-up** · We could try and tweak this email to skip questions, say we're investigating, ask different questions, etc.

---

<a id="run-006"></a>

## 006 — POST /responses

**Run** · ~2026-12-20T18:52:55.040Z · OpenAI Sandbox · OpenAI API Lab / 01 Responses / POST /responses  
**Goal** · Summarization - To summarize a very long customer service complaint into one sentence  
**Expected** · HTTP 200 · Expect to get one carefully written sentence back

| Variable | Effective value |
| --- | --- |
| model | gpt-6.2-sol |
| prompt | To the Customer Relations & Executive Escalation Team, I am writing this formal complaint because my experience with your company over the past six weeks has gone from a minor inconvenience to an exhausting cycle of broken promises, contradictory information, and outright dismissal. At this point, I |
| expected_status | 2xx |

### Request

`POST https://api.openai.com/v1/responses`

```json
{
  "model": "gpt-6.2-sol",
  "input": "To the Customer Relations & Executive Escalation Team, I am writing this formal complaint because my experience with your company over the past six weeks has gone from a minor inconvenience to an exhausting cycle of broken promises, contradictory information, and outright dismissal. At this point, I have spent roughly nine hours across phone queues, chat transcripts, and emails trying to resolve what should have been a straightforward purchase—and I am still out $418.73 with nothing usable to show for it. Timeline of What Went Wrong. November 4 (Order Placement): I placed Order #849201 for a countertop espresso machine and a two-year protection plan. The product page clearly stated 'In Stock — Ships Within 2 Business Days.' My card was charged immediately. November 11 (First Delay): After no tracking number arrived, I contacted support via live chat. Agent #1 told me the warehouse was 're-indexing inventory' and promised the unit would ship by November 14. No revised confirmation email was ever sent. November 19 (Wrong Item Delivered): A box finally arrived on my porch—containing a $65 milk frother instead of the espresso machine. The packing slip inside still listed the espresso machine. November 21 (Return Authorization & Double Charge): I called support to arrange a return. Agent #2 issued a return label, assured me a replacement would dispatch once the carrier scanned the parcel, and somehow processed a second charge for the full machine balance while the original charge was still posted. December 3 (Missing Credit & Contradictory Answers): Carrier tracking confirmed the return arrived at your depot on November 26. When I followed up, Agent #3 claimed the warehouse had 'no record of the return,' blamed third-party courier, and told me I needed to wait another 10 to 15 business days before a supervisor could even review the duplicate charge. December 14 (Dropped Escalation): A promised callback from a team lead never happened. When I called back on December 17, I was transferred three times, disconnected once, and told by the final representative that my case had been 'closed as resolved' because a generic automated survey went out. Why This Matters Beyond the Receipt I understand supply chains hiccup and software glitches happen. What is unacceptable is the lack of ownership at every single handoff: 1) No single source of truth: Every channel gave me a different story. Chat said it shipped; phone said it was backordered; email said my refund was 'pending review.' 2) Financial friction: Carrying a duplicate charge through the holiday season—plus paying out of pocket for a temporary replacement so I wasn't left empty-handed—turned a retail mistake into a real budget headache.3) Wasted time: Being told to 'just be patient' after reading back the same order number for the sixth time isn't customer service; it's attrition. Resolution Requested To close this out without a chargeback dispute or a formal consumer protection filing, please confirm all"
}
```

### Response

HTTP 200 · 8395 ms · 4.67 KB · Filtered  
Tokens (input / output / total) · 746 / 643 / 1389

```text
{
  "access_programs": {
    "cyber": "standard"
  },
  "background": false,
  "billing": {
    "payer": "developer"
  },
  "completed_at": 1797792783,
  "created_at": 1797792775,
  "error": null,
  "frequency_penalty": 0,
  "id": "[removed]",
  "image": {
    "context_compression": "disabled"
  },
  "incomplete_details": null,
  "input_transformations": [],
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "model": "gpt-6.2-sol",
  "moderation": null,
  "object": "response",
  "output": [
    {
      "content": [],
      "encrypted_content": "gAAAAABrKCQIeOsjTcw_V598CUG5yo3wQNStzT9iJPVSPlnRwdZERjfrbNMfgIhOsC-Wn5yHBDrsI7EWMDxw4TfuW889RB1lZyBmsHt0rJGaXe5zpongNa1N07E-cB99Bwf2nFMsWx3r0hWU99lMo5T1pHntmfaKcS9cg0iKATUyuT1s7lACgfmP6qd0BsMTnxlW5yseq4_xC8CdetU_XREvQPSo1BJo6bRC9iWNaY_kARBipNa8FRH8vj5PivMixAOY55nOX3Kqj7nIdhkBJQ-lAfKXrFahe_gGUxNuYhYl9WghSE_4NpeYnHx29NHMG2D5ICcaWt1afA3JpjX5Rts4Pqf8Xhkfk7Nn0rRdRIIsIUh7zt4V5GHf8heGe9pXaomD1-yuJDBCRuuam3Uza8HzUl7cjJhYRQjsPQdjxu0zVSdxi23UvsAjIM_yAphYn6vrq2QEFHQMuye9WXY3eUWCM-Fxo2bCvELuJPu4nC4eKFbKG2gIMSBW_YL4zrNwlXhMbdTHGAzosw5xAscVZRc6RRM546n9Y5qm88xJz0d6-_LJEi6SlpZ06I5yAbGIH2UMFJcMvHky5ij6ObEIjKGodVqei1q5cbf_DouF-CIv2PgTcxJ9S-LhTkxHve4ElI6rdibhbQRkF3oyEg3RoeGdPjlijlDUSchmeAaHnNAW1YHrvi02YPRJ-nTET_7WOX96pUWTeA399gL1jBmgguIMH574mMqjBKHRUrZ4y9wCSaHonMCd9fozJT_d2uKhYKH58hql00AghTF7-K-FK5aiI3UtMYAF7n-FcxOIOHHHS3NKfttSZ39ENK8elinAnrLQEY6WVYaZ9aBfQBduN-BY8kbiBMmChWuKLAKmsylhHHlAcj7ZcdZW1gUu76oil7Yg04O_BnClfkcymegHPHkMe3_jfSj8ohM3gm0iw2aynnNyVL96qArNIGXcdgigR9mSZvBNuQi7_YNN8kjsDvoALXezxIDSeXtpARmmwOourTW245s78jJtaW_fOsBTKmBaQPRA4xi5Sj4tO2B4C7X-J60mp7qPUS_AjQ8NmcF8ns4_McBGnG1oJrfSuEbTpSCNo5UfKJdP07HL2AdU307jCINpuvuo9Xa3BlJ0mkYzvl7qJeQqQt_-antmd4zopzrgMb6a2sYwN4aryg5Szt0NhzXNP_qq9eYsSNXqTx9EoxwSM5Y7Tag-lbB_wTf3E-SGMTLVR8WzJTgwUbo2UNFHMEQe0ogg9rslZZOacsNbo3qHYfO-BUNge7gnd4AmHILN6moTkVwl2UnEdqfrMkDlNOwFWItbv_CjHgh3_AJBkU2TihDosq4AOI3EdRJUOX15chGztJq7wh_u1lEuJEAKJkWMo1sHF-VkQEW766laT5HsDqPO-Aa41eSXmIQaeIpyEPYuBMR6nFN5vyR9QESDPucUDJWtbqaXYYh7XUOGJ-JrIUu-xBWbXR-_i9Ja2YBoTJd-ZmqHIRZNRU10Lm1KX3bQ1aP62R_baKA9h4u1-_Ayylt0dISvv8w_ES6Ro0LmrCJVz_jE4y_OBFkmPQxC0v4lxHE5YjYLRMbUXDVK_1NmepY8zAjWl0Bvgo3CqysAeIaql-mODrmeS6JkW5Y4ani_iVNHlP3wqmh5pSTDvFvXVAdpGq_RJ0NkF7TMgPoeUs_tnpTlIqGS-enhozlACtZEmP9JW6v6gTzjx-6RXv05VHranFPLRAM8bXt8iDw5_V50iBc9PxtQGm7sS9VVSFPufK0D3W8WL3_6-qyd2PtxT1BUDNVRZhDeMZdyF0_BNyWypa1lzxT8AY5WasclLE08eeJN2WCBSDM3E_E3xfxZoiRNQq7XYI9p7kZLQlrIrehvKrN41KL6rM--gZqaNWpkZXdet_uvlNCgqQurc6BKQ8ict4Q7TMrzqN2xnZ2eaq86IGhHPddAUQqqpYaoKaq4eY2eXijBpGLhHCI1tVlPeZcRi6d7s_mDelE5-9C4R0Wdz--DejFPsCiSCVjrn-vCNo7SZ_iD_P05UfoC1P_TvUcuhLhK92vISKRF_rkQoyaZjiLGGqqAGw7t55mqsfvYo-hkeodC9OomRGbZwCTaCg1XegN5kJpzQ9OvnS4kSs5-D5se8Yohe0W_YF5fto_UcGi1sMDPeAuzAialFMCpdfdu2yWMYkhVbnZKRuKSQGZTkF1z6uo9hk9PodQ4ebjGADzD6RI4iwWYVC5QZIxCZjbHcG1oshxSD-dsSXaDzi7HIpoNe_nMPOJm48mWEmppMZVx5QqB7e9i53WlIo_F6mN3lZsG_xwm-XVzzt3mah1GnuaczoC-mkuwew8ZlgyzO03snUujtgA-6pTCdSfUSRflC6QmdXjcO3g6eCknb7LNSoyC2cpW9Udvejgk54_x46vZv7eSaKmMv3UHRoxDRjN2fhkUxaL8Xdr_aBXVWMf_fYPzw-u0wR4oz12ADwB_iIgM3P_Prm1jxU8mDWfgyXa1fvP9whMMQoYdcZu1ZtqW_YUg8KVtle1sqU7xm77Aief9igwKerYYv48U_TV5bubkbsdm5U-cVRX9_ejmpeUABuJXqfOXb6_EV_xGXXlegpht3tdcneumZykkLhNhcfKQUFH9tngZ8wLSs_rykOHvzPgrwD9ug_T2w290e0qgmTc3qpzfu3Cjp9ShjY2ZqrmrSlxmM7IlV2hx592_NEVecHPMTWoyr2TfaU99dur-p0Bvy14qTOzgP7Xzxc5PS-JZfiOQz2jHQTV0x9d2wRtvDApwC2ou-Rn7fJ5C6VaenGzRlRGC7RDXSbm9NzCf-fv-q0V-fN1c8knzRsUNN_On9w1wfBbQixX0PTht_07v829RxG4wnVUvnHjk78P_7sCkVWUpq3DjpiV9GEn5NK8fb6BF7Nz8MzQ4PkqUy9oW_1lkPbALA5sB3yqtyQnuC5gNssmU8Rx8oYYFk05KqUmkyWuNBYAcYf4EPDrqFBpth_9vU_GHwQmnKe1TYtX1jp8Irxs=",
      "id": "rs_0120747de655db54006b282408d6c487d1beed2d504fad7e2f",
      "summary": [],
      "type": "reasoning"
    },
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "**Subject: Executive Escalation Requested — Order #849201, Incorrect Delivery and Duplicate Charge**\n\nDear Customer Relations and Executive Escalation Team,\n\nI’m requesting that you reopen Order #849201 and assign it to someone authorized to resolve it. Over the past six weeks, I’ve spent roughly nine hours on calls, chats, and emails. I’m still out $418.73, I have not received the espresso machine I ordered, and my case was closed without a resolution.\n\n**Timeline**\n\n- **November 4:** I ordered a countertop espresso machine and a two-year protection plan. The product page stated, “In Stock — Ships Within 2 Business Days,” and my card was charged immediately.\n- **November 11:** With no tracking number issued, I contacted support. The chat agent said the warehouse was “re-indexing inventory” and promised shipment by November 14. I never received an updated confirmation.\n- **November 19:** I received a $65 milk frother instead of the espresso machine, even though the packing slip listed the machine.\n- **November 21:** A phone agent issued a return label and said a replacement would ship once the carrier scanned the return. A second charge for the full machine balance was processed while the original charge was still posted.\n- **December 3:** Although carrier tracking showed that the return reached your depot on November 26, a support agent said the warehouse had no record of it and told me to wait another 10 to 15 business days before a supervisor could review the duplicate charge.\n- **December 14–17:** A promised callback did not happen. When I called again on December 17, I was transferred three times and disconnected once. The final representative told me the case had been marked “resolved” after an automated survey was sent.\n\nThe initial shipping error could have been corrected quickly. Instead, I received conflicting updates across chat, phone, and email, carried a duplicate charge through the holiday season, and paid out of pocket for a temporary replacement.\n\n**Requested resolution**\n\nPlease have someone authorized to resolve this case respond in writing within **five business days** and confirm:\n\n1. **Refunds:** A full 
… [excerpt]
```

**Verdict** · FAIL  
**Evidence** · HTTP status matched expectation. I forgot to ask it to summarize the complaint, so even though there was 200, it was an error  
**Follow-up** · Adjust the prompt to ask for a summary

---

<a id="run-007"></a>

## 007 — POST /responses

**Run** · ~2026-12-20T18:57:10.171Z · OpenAI Sandbox · OpenAI API Lab / 01 Responses / POST /responses  
**Goal** · Summarization - to summarize a very long customer complaint into one sentence, after trying once and failing  
**Expected** · HTTP 200 · One good summarized sentence of the issue

| Variable | Effective value |
| --- | --- |
| model | gpt-6.2-sol |
| prompt | Please summarize the following complaint into one sentence: To the Customer Relations & Executive Escalation Team, I am writing this formal complaint because my experience with your company over the past six weeks has gone from a minor inconvenience to an exhausting cycle of broken promises, contrad |
| expected_status | 2xx |

### Request

`POST https://api.openai.com/v1/responses`

```json
{
  "model": "gpt-6.2-sol",
  "input": "Please summarize the following complaint into one sentence: To the Customer Relations & Executive Escalation Team, I am writing this formal complaint because my experience with your company over the past six weeks has gone from a minor inconvenience to an exhausting cycle of broken promises, contradictory information, and outright dismissal. At this point, I have spent roughly nine hours across phone queues, chat transcripts, and emails trying to resolve what should have been a straightforward purchase—and I am still out $418.73 with nothing usable to show for it. Timeline of What Went Wrong. November 4 (Order Placement): I placed Order #849201 for a countertop espresso machine and a two-year protection plan. The product page clearly stated 'In Stock — Ships Within 2 Business Days.' My card was charged immediately. November 11 (First Delay): After no tracking number arrived, I contacted support via live chat. Agent #1 told me the warehouse was 're-indexing inventory' and promised the unit would ship by November 14. No revised confirmation email was ever sent. November 19 (Wrong Item Delivered): A box finally arrived on my porch—containing a $65 milk frother instead of the espresso machine. The packing slip inside still listed the espresso machine. November 21 (Return Authorization & Double Charge): I called support to arrange a return. Agent #2 issued a return label, assured me a replacement would dispatch once the carrier scanned the parcel, and somehow processed a second charge for the full machine balance while the original charge was still posted. December 3 (Missing Credit & Contradictory Answers): Carrier tracking confirmed the return arrived at your depot on November 26. When I followed up, Agent #3 claimed the warehouse had 'no record of the return,' blamed third-party courier, and told me I needed to wait another 10 to 15 business days before a supervisor could even review the duplicate charge. December 14 (Dropped Escalation): A promised callback from a team lead never happened. When I called back on December 17, I was transferred three times, disconnected once, and told by the final representative that my case had been 'closed as resolved' because a generic automated survey went out. Why This Matters Beyond the Receipt I understand supply chains hiccup and software glitches happen. What is unacceptable is the lack of ownership at every single handoff: 1) No single source of truth: Every channel gave me a different story. Chat said it shipped; phone said it was backordered; email said my refund was 'pending review.' 2) Financial friction: Carrying a duplicate charge through the holiday season—plus paying out of pocket for a temporary replacement so I wasn't left empty-handed—turned a retail mistake into a real budget headache.3) Wasted time: Being told to 'just be patient' after reading back the same order number for the sixth time isn't customer service; it's attrition. Resolution Requested To close this out without a chargeback disput"
}
```

### Response

HTTP 200 · 2626 ms · 1.02 KB · Filtered  
Tokens (input / output / total) · 755 / 80 / 835

```json
{
  "access_programs": {
    "cyber": "standard"
  },
  "background": false,
  "billing": {
    "payer": "developer"
  },
  "completed_at": 1797793032,
  "created_at": 1797793030,
  "error": null,
  "frequency_penalty": 0,
  "id": "[removed]",
  "image": {
    "context_compression": "disabled"
  },
  "incomplete_details": null,
  "input_transformations": [],
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "model": "gpt-6.2-sol",
  "moderation": null,
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "After six weeks and roughly nine hours dealing with shipping delays, a wrong-item delivery, a duplicate charge, and failed support escalations, Jordan Taylor remains out $418.73 on Order #849201 and requests written confirmation within five business days of a full refund of the outstanding charges, resolution of the two-year protection plan, and a goodwill gesture proportionate to the time lost.",
          "type": "output_text"
        }
      ],
      "id": "[removed]",
      "phase": "final_answer",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "prompt_cache_retention": "24h",
  "reasoning": {
    "context": "all_turns",
    "effort": "medium",
    "mode": "standard",
    "summary": null
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 1,
  "text": {
    "format": {
      "type": "text"
    },
    "verbosity": "medium"
  },
  "tool_choice": "auto",
  "tool_usage": {
    "image_gen": {
      "input_tokens": 0,
      "input_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "output_tokens": 0,
      "output_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "total_tokens": 0
    },
    "web_search": {
      "num_requests": 0
    }
  },
  "tools": [],
  "top_logprobs": 0,
  "top_p": 1,
  "truncation": "disabled",
  "usage": {
    "input_tokens": 755,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cache_write_tokens_details": {
        "ttl_12h_tokens": 0,
        "ttl_30m_tokens": 0
      },
      "cached_tokens": 0
    },
    "output_tokens": 80,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 835
  },
  "user": null,
  "metadata": {}
}
```

**Verdict** · PASS  
**Evidence** · HTTP status matched expectation. Got a high quality summary sentence back this time.  
**Follow-up** · If it was real, review the original text and make sure everything you need to communicate to the person receiving the one sentence version is included.

---

<a id="run-008"></a>

## 008 — POST /responses

**Run** · ~2026-12-20T19:00:13.713Z · OpenAI Sandbox · OpenAI API Lab / 01 Responses / POST /responses  
**Goal** · Products - to see how ChatGPT does at writing a basic product description  
**Expected** · HTTP 200 · An appropriately sized product description that helps to sell the product

| Variable | Effective value |
| --- | --- |
| model | gpt-6.2-sol |
| prompt | Write a product description for an orange guitar pick. |
| expected_status | 2xx |

### Request

`POST https://api.openai.com/v1/responses`

```json
{
  "model": "gpt-6.2-sol",
  "input": "Write a product description for an orange guitar pick."
}
```

### Response

HTTP 200 · 2652 ms · 0.95 KB · Filtered  
Tokens (input / output / total) · 16 / 64 / 80

```json
{
  "access_programs": {
    "cyber": "standard"
  },
  "background": false,
  "billing": {
    "payer": "developer"
  },
  "completed_at": 1797793216,
  "created_at": 1797793214,
  "error": null,
  "frequency_penalty": 0,
  "id": "[removed]",
  "image": {
    "context_compression": "disabled"
  },
  "incomplete_details": null,
  "input_transformations": [],
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "model": "gpt-6.2-sol",
  "moderation": null,
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "Add a pop of color to your playing with this bright orange guitar pick. It’s easy to spot in a crowded gig bag or on a dim stage, so you can spend less time looking for your pick and more time playing. Keep one handy for practice, rehearsals, or your next gig.",
          "type": "output_text"
        }
      ],
      "id": "[removed]",
      "phase": "final_answer",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "prompt_cache_retention": "24h",
  "reasoning": {
    "context": "all_turns",
    "effort": "medium",
    "mode": "standard",
    "summary": null
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 1,
  "text": {
    "format": {
      "type": "text"
    },
    "verbosity": "medium"
  },
  "tool_choice": "auto",
  "tool_usage": {
    "image_gen": {
      "input_tokens": 0,
      "input_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "output_tokens": 0,
      "output_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "total_tokens": 0
    },
    "web_search": {
      "num_requests": 0
    }
  },
  "tools": [],
  "top_logprobs": 0,
  "top_p": 1,
  "truncation": "disabled",
  "usage": {
    "input_tokens": 16,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cache_write_tokens_details": {
        "ttl_12h_tokens": 0,
        "ttl_30m_tokens": 0
      },
      "cached_tokens": 0
    },
    "output_tokens": 64,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 80
  },
  "user": null,
  "metadata": {}
}
```

**Verdict** · PASS  
**Evidence** · HTTP status matched expectation. We got a good start on this product description, and the response is trying to sell the product. 
**Follow-up** · In a real test I would work with this more to tie it to the real product, as the current response is very generic.

---

<a id="run-009"></a>

## 009 — POST /responses

**Run** · ~2026-12-20T19:04:05.901Z · OpenAI Sandbox · OpenAI API Lab / 01 Responses / POST /responses  
**Goal** · _Add scenario_  
**Expected** · HTTP 2xx · _Add output condition_

| Variable | Effective value |
| --- | --- |
| model | gpt-6.2-sol |
| prompt | Translate this review into French: Wow, this orange guitar pick is an incredible thing. Every time I lose it, even in the dark clubs during my gigs, I'm able to find it thanks to its bright orange colour. It always keeps my guitar strumming and ever since I started playing with it, I'm better than S |
| expected_status | 2xx |

### Request

`POST https://api.openai.com/v1/responses`

```json
{
  "model": "gpt-6.2-sol",
  "input": "Translate this review into French: Wow, this orange guitar pick is an incredible thing. Every time I lose it, even in the dark clubs during my gigs, I'm able to find it thanks to its bright orange colour. It always keeps my guitar strumming and ever since I started playing with it, I'm better than Slash. High praise from a guy who could only play 'Smoke on the Water' before! If you're reading this, buy one."
}
```

### Response

HTTP 200 · 2643 ms · 1.09 KB · Filtered  
Tokens (input / output / total) · 96 / 111 / 207

```json
{
  "access_programs": {
    "cyber": "standard"
  },
  "background": false,
  "billing": {
    "payer": "developer"
  },
  "completed_at": 1797793448,
  "created_at": 1797793446,
  "error": null,
  "frequency_penalty": 0,
  "id": "[removed]",
  "image": {
    "context_compression": "disabled"
  },
  "incomplete_details": null,
  "input_transformations": [],
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "model": "gpt-6.2-sol",
  "moderation": null,
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "Waouh, ce médiator orange est incroyable ! Chaque fois que je le perds, même dans les clubs aux lumières tamisées où je joue, je le retrouve grâce à son orange vif. Avec lui, je n’arrête plus de gratter les cordes, et depuis que je l’utilise, je joue mieux que Slash. Et c’est pas peu dire, venant d’un gars qui, avant, ne savait jouer que « Smoke on the Water » ! Si vous lisez ça, achetez-en un.",
          "type": "output_text"
        }
      ],
      "id": "[removed]",
      "phase": "final_answer",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "prompt_cache_retention": "24h",
  "reasoning": {
    "context": "all_turns",
    "effort": "medium",
    "mode": "standard",
    "summary": null
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 1,
  "text": {
    "format": {
      "type": "text"
    },
    "verbosity": "medium"
  },
  "tool_choice": "auto",
  "tool_usage": {
    "image_gen": {
      "input_tokens": 0,
      "input_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "output_tokens": 0,
      "output_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "total_tokens": 0
    },
    "web_search": {
      "num_requests": 0
    }
  },
  "tools": [],
  "top_logprobs": 0,
  "top_p": 1,
  "truncation": "disabled",
  "usage": {
    "input_tokens": 96,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cache_write_tokens_details": {
        "ttl_12h_tokens": 0,
        "ttl_30m_tokens": 0
      },
      "cached_tokens": 0
    },
    "output_tokens": 111,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 207
  },
  "user": null,
  "metadata": {}
}
```

**Verdict** · REVIEW  
**Evidence** · HTTP status matched expectation. _Review content and Postman tests._  
**Follow-up** · _Add notes_

---

<a id="run-010"></a>

## 010 — POST /responses

**Run** · ~2026-12-20T19:07:03.279Z · OpenAI Sandbox · OpenAI API Lab / 01 Responses / POST /responses  
**Goal** · Classification - see if a basic customer complaint can be classified correctly by the model
**Expected** · HTTP 200 · Correct classification

| Variable | Effective value |
| --- | --- |
| model | gpt-6.2-sol |
| prompt | Classify this ticket as shipping, billing or technical support. My credit card was charged twice. |
| expected_status | 2xx |

### Request

`POST https://api.openai.com/v1/responses`

```json
{
  "model": "gpt-6.2-sol",
  "input": "Classify this ticket as shipping, billing or technical support. My credit card was charged twice."
}
```

### Response

HTTP 200 · 1647 ms · 0.79 KB · Filtered  
Tokens (input / output / total) · 25 / 5 / 30

```json
{
  "access_programs": {
    "cyber": "standard"
  },
  "background": false,
  "billing": {
    "payer": "developer"
  },
  "completed_at": 1797793624,
  "created_at": 1797793623,
  "error": null,
  "frequency_penalty": 0,
  "id": "[removed]",
  "image": {
    "context_compression": "disabled"
  },
  "incomplete_details": null,
  "input_transformations": [],
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "model": "gpt-6.2-sol",
  "moderation": null,
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "Billing",
          "type": "output_text"
        }
      ],
      "id": "[removed]",
      "phase": "final_answer",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "prompt_cache_retention": "24h",
  "reasoning": {
    "context": "all_turns",
    "effort": "medium",
    "mode": "standard",
    "summary": null
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 1,
  "text": {
    "format": {
      "type": "text"
    },
    "verbosity": "medium"
  },
  "tool_choice": "auto",
  "tool_usage": {
    "image_gen": {
      "input_tokens": 0,
      "input_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "output_tokens": 0,
      "output_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "total_tokens": 0
    },
    "web_search": {
      "num_requests": 0
    }
  },
  "tools": [],
  "top_logprobs": 0,
  "top_p": 1,
  "truncation": "disabled",
  "usage": {
    "input_tokens": 25,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cache_write_tokens_details": {
        "ttl_12h_tokens": 0,
        "ttl_30m_tokens": 0
      },
      "cached_tokens": 0
    },
    "output_tokens": 5,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 30
  },
  "user": null,
  "metadata": {}
}
```

**Verdict** · PASS  
**Evidence** · HTTP status matched expectation. ChatGPT was correct, it's a Billing issue.
**Follow-up** · None.

---

<a id="run-011"></a>

## 011 — POST /responses

**Run** · ~2026-12-20T19:10:32.043Z · OpenAI Sandbox · OpenAI API Lab / 01 Responses / POST /responses  
**Goal** · Coding - Test the response coding capabilities by asking for a basic ecommerce sign up form script  
**Expected** · HTTP 200 · A working JS function for email validation.

| Variable | Effective value |
| --- | --- |
| model | gpt-6.2-sol |
| prompt | Write a JavaScript function that validates an email address. |
| expected_status | 2xx |

### Request

`POST https://api.openai.com/v1/responses`

```json
{
  "model": "gpt-6.2-sol",
  "input": "Write a JavaScript function that validates an email address."
}
```

### Response

HTTP 200 · 5109 ms · 4.50 KB · Filtered  
Tokens (input / output / total) · 17 / 358 / 375

```text
{
  "access_programs": {
    "cyber": "standard"
  },
  "background": false,
  "billing": {
    "payer": "developer"
  },
  "completed_at": 1797793837,
  "created_at": 1797793832,
  "error": null,
  "frequency_penalty": 0,
  "id": "[removed]",
  "image": {
    "context_compression": "disabled"
  },
  "incomplete_details": null,
  "input_transformations": [],
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "model": "gpt-6.2-sol",
  "moderation": null,
  "object": "response",
  "output": [
    {
      "content": [],
      "encrypted_content": "gAAAAABrKCgqslGYw837YNlU2r4Qaog0taZn7yI1vQofAkR62Ne5Ykt2LYehWIOKvuVV0hiHFE14UCXKJdpfpm_FjpleW4ewF4KeVobVP-icmDt7rwRlO_zs4fZvnR7RyEdlhsHquAbyEP8bjbbF0Mi9R3rbqDNZzMaWokrO_IE8xjxLxB15TpB8UZXzgzZGA07GbCUpQA1UM_0oV6OkJ6CpXKeYwXunJslWU-LkjRzvC22i6_Q9bBr6D-_QLXlVu_F3gHgkpev9R9GaJhEeXf3CNmyKsdhwJAihG7-FCEpN0Umy7k7zXvce5Yuwzur1a26MWYix3w3VFepluAUjJ9Qh9CObmQJKNa_r5bI4WxRg8nMwmg8b-H_bPOsl2EUXDE8h60JCJfFiVlqiImdei1QEMdqE5rVvq4_RgCzWnBzD02vQ90dcS8Ho1eKmoHq2a3E5b_gRwlcuweIJSAeK-j8f5jgfQ6aSNAq2g59A7UbfQxzNbdAaRO_MdFbCKVLw0SCthrUaA6iSzcU_PcVHBlNYImFyoK_M8K7S9RfAcb1dDsA-zhUSU7SGHTNECLyAvoBUCV2FmxKOjpJgnQz1HKAcmMGqPNA2DPRhOhNgEHpKUG1TJ0wPNDRkFaAtoc8SU_Fn4GvTsY3byxYysC2c69FQrsw68EIHYlJI_awtDeC-iz1_v7QLqcE-ycb-NyR5dSiRAs61lmdhFdnK8RWI4B8jxxANbNt_QZge9eNuEsVGKuA4PETes-5Qk1eQgbIxuDY4Q4ApuvkMPI1hmepZj1XCGz5N6-kDoBxSEL3uxX1NrohWbvaAhgfwY1_R3wrxbXweBY3uypIRhHsedAuziOezFATOJAVJBWZmgk_ICAs493gEvXTVWsj2ENQmhl9eq_WzsX0yLXT3iuNCDapQ1gT3o4z6nDC4rCazMc3DWCwPwjxBukg_sY9f2E8T8dGJ0XoYh_5BduHsc_KQsC_t9ur2p_pQRjxz9M-P3SyBAFG9_OC5mr-_QzdQN2DcZQc0zR8W7vXwlLiyVmyBXZbslNgTW6suMvcUluTz2Xxh7ZpeRJOYf3ANgarH6JanAu-pyB2Yrk09OedwhD3NFTwfZZFVwBWDJsGTtCZkEton6pD8vpPq6BH6GH003MFcGasBg-O4ZijLgZHEalflCHjRST_ryXJpm2-K_j3Jc5q6rIx9bX3-UZOrHC4lgUIu_qlsuWRJ8_VaNp-eIxh4UEG4T8xVNdA3mJob6P_dmg7c-wWEuu6mzVX1Uh8ezn8-Mmg5w3CJFUhXlFnt0JwSYCfGw-MEcw4708kSmhPKV-Uh3ATU6c7rBkTT-bYdCjOHoZTVGEuLSRXODrYff5Om4CGLER_HExNCmK94WYZiDSa2Ym0kv6YEVx5R3o0PuVK8fllS_KXRGNqB2g3h5i6fL4OgRP3sw5EDvubVqHvsmrTshzchejCrt5DCEjQKK1zfl6I9uHGtG4VF7EFSpdIn8zzDlN3WrasORn421pxXehKDMJOkbZWDIC7RKjtMHmETrmoDjRypZXBJqSlse7adhdcnfPUVxjav84S9dwPAOxTR33r4-zGj6xvfhKIZMNnpu0BK6Ww5Ve5NTWgwzUx6P3HwVoC_l28fb9PCkpYDM5qX_GOd9iYrsKh-xr-9dY3syqKCWPavPMccVVt9z98SGsHNKFkB9rlkHRLVBLYQXMjR-vzmnJlpkCG77yeGQ6xlL_q24rtOus4KzeqNX9HlCtRt6pj7ZwGcWPyuzYyvS9OhTuXkDLvTA-ADz-O6CuuKFJEy1vBWH4_3yaI_9bvCMn2hTQZ_AbAEt27L8p2-Sit0ykpBTBtgdKIEIhTC3kukSlKj0zFe7jRxqelH7Ty7XMHrpayWZuTnnPNISB_o62SULDLIa5bsIwNRsWS38MZibf4HatSJI4WR4dlQ91KZMJtHOHRGLr7cdOOZdRVQbsKJ_wubGKcTuFaJM4EsKd5gJHDh5d8C06NtobN7OEz9J-o_vCxS7tTXWLqYnq3DjeZUe8sbX1JxYz6Ll7vzvryC7B-Eyy6co1H9wi29Js_k4X6E0jjpaiRiYUlhuYMaSuJtnBCcMUGfKEQuTa92fYBj9qUsNVe6C3bJ6kguJwLfrGQRTZdOk88Co60Veugdfc4X0cv_xKdHIgZX14xY9DPA_s4sXoyDzIcns36MqVGrc6xkrXeP66De5hzNBhkpgDQGNFONxqP3AU6wt2zECRUKBfJqIy1_XlS8pHIGHt4Ke-qw7hsw1_d0Vt5aH_HQurDr4QNbzLNrctJiwf5m8TLh2dl8Llj650mXIoe_WcfRqD7HlZlPmT8Q5wgzIYFahj5QSFw8gZJzgjPy7X1lI2_l7kCBds5nDUUhDPL5yik9P2jyNg6QS5tLZB1ApOoXCbWmaQRQAZHRmuhVRHzY4z1jQGv63BsUZjKvb-7S6BmrPR58gCgzk_QLDEFdk-5b1FpnbelHXQpGNYHZ3sJH4SkvcWlSRtAvj5EHERXMEFEcahlbH7EKWJ2FLXzDtc833MTsNIt2A_riENN43t3byogLmiNepgAk6HKrYyTAGmNhNCDnVmnWvFTktFv-PjKgwsONWWcUrv7vJpaOHpIoq7HYRRC82__Kxx0b6gWtswSpozhOR7U6CBkEDEPVDdZGFK2rXwelbV5rkCRuzAL3noNk44xI8_lBKO8r7msCoU1eSYYoLUzDJxkMgi0pXDOqDkULT4HUKGAbsGoHnncoLmArY1xIPxiMSfwWmrhS1qhXGMJ-WwfPbxTndx0F5kIhvHF5pj95LkQBFeCXw-Ey3nhFx9-SuPT7eiyILJmnetYcE82bTTEU7vTiQTUHcFVrO8WPfttTzdwY3XTvWrO3o5sYAUKZbG3I7w-4GB7y43-VjtQmuAhl9AClXkCGWu633c5Dz_4rPHz-UtobqtrbLJNnOAl5bmaXQyUlFmvwKEiGSsFBLCDmg7ZusY37M4DQYO2wXxNimZUPSY6HZgEI",
      "id": "rs_062724d78e59a0de006b28282ab19887d196f10bfaf2111145",
      "summary": [],
      "type": "reasoning"
    },
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "\u0060\u0060\u0060javascript\nfunction isValidEmail(value) {\n  if (typeof value !== \"string\" || value.length > 254 || /\\s/.test(value)) {\n    return false;\n  }\n\n  const parts = value.split(\"@\");\n  if (parts.length !== 2) return false;\n\n  const [local, domain] = parts;\n  const atom = /^[a-z0-9!#$%&'*+\\/=?^_`{|}~-]+$/i;\n  const label = /^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$/i;\n  const labels = domain.split(\".\");\n\n  return (\n    local.length <= 64 &&\n    local.split(\".\").every(part => atom.test(part)) &&\n    labels.length >= 2 &&\n    labels.every(part => label.test(part))\n  );\n}\n\u0060\u0060\u0060\n\nThis checks common email formats and rejects consecutive dots and domain labels that start or end with a hyphen. It intentionally excludes uncommon valid formats, such as quoted local parts. To verify that a user can receive mail at the address, send a confirmation link or code.",
          "type": "output_text"
        }
      ],
      "id": "[removed]",
      "phase": "final_answer",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "prompt_cache_retention": "24h",
  "reasoning": {
    "context": "all_turns",
    "effort": "medium",
    "mode": "standard",
    "summary": null
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 1,
  "text": {
    "format": {
      "type": "text"
    },
    "verbosity": "medium"
  },
  "tool_choice": "auto",
  "tool_usage": {
    "image_gen": {
      "input_tokens": 0,
      "input_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "output_tokens": 0,
      "output_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "total_tokens": 0
    },
    "web_search": {
      "num_requests": 0
    }
  },
  "tools": [],
  "top_logprobs": 0,
  "top_p": 1,
  "truncation": "disabled",
  "usage": {
    "input_tokens": 17,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cache_write_tokens_deta
… [excerpt]
```

**Verdict** · PASS  
**Evidence** · HTTP status matched expectation. When checked, the function works properly, and the description is helpful. 
**Follow-up** · Implement function on website or adjust as needed (i.e. change "value" or any other labels).

---

<a id="run-012"></a>

## 012 — POST /responses

**Run** · ~2026-12-20T19:16:44.231Z · OpenAI Sandbox · OpenAI API Lab / 01 Responses / POST /responses  
**Goal** · Extraction - see if ChatGPT can correctly identify customer name and order ID through context from a given sentence  
**Expected** · HTTP 200 · Correct name and order number returned

| Variable | Effective value |
| --- | --- |
| model | gpt-6.2-sol |
| prompt | Extract the order number and customer name from this message. Dave Tyson is asking about order 1234567789. |
| expected_status | 2xx |

### Request

`POST https://api.openai.com/v1/responses`

```json
{
  "model": "gpt-6.2-sol",
  "input": "Extract the order number and customer name from this message. Dave Tyson is asking about order 1234567789."
}
```

### Response

HTTP 200 · 1834 ms · 0.82 KB · Filtered  
Tokens (input / output / total) · 29 / 18 / 47

```json
{
  "access_programs": {
    "cyber": "standard"
  },
  "background": false,
  "billing": {
    "payer": "developer"
  },
  "completed_at": 1797794205,
  "created_at": 1797794205,
  "error": null,
  "frequency_penalty": 0,
  "id": "[removed]",
  "image": {
    "context_compression": "disabled"
  },
  "incomplete_details": null,
  "input_transformations": [],
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "model": "gpt-6.2-sol",
  "moderation": null,
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "Order number: 1234567789  \nCustomer name: Dave Tyson",
          "type": "output_text"
        }
      ],
      "id": "[removed]",
      "phase": "final_answer",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "prompt_cache_retention": "24h",
  "reasoning": {
    "context": "all_turns",
    "effort": "medium",
    "mode": "standard",
    "summary": null
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 1,
  "text": {
    "format": {
      "type": "text"
    },
    "verbosity": "medium"
  },
  "tool_choice": "auto",
  "tool_usage": {
    "image_gen": {
      "input_tokens": 0,
      "input_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "output_tokens": 0,
      "output_tokens_details": {
        "image_tokens": 0,
        "text_tokens": 0
      },
      "total_tokens": 0
    },
    "web_search": {
      "num_requests": 0
    }
  },
  "tools": [],
  "top_logprobs": 0,
  "top_p": 1,
  "truncation": "disabled",
  "usage": {
    "input_tokens": 29,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cache_write_tokens_details": {
        "ttl_12h_tokens": 0,
        "ttl_30m_tokens": 0
      },
      "cached_tokens": 0
    },
    "output_tokens": 18,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 47
  },
  "user": null,
  "metadata": {}
}
```

**Verdict** · PASS  
**Evidence** · HTTP status matched expectation. Customer name and order number returned correctly.  
**Follow-up** · Get back to the customer, if that's the scenario.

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
