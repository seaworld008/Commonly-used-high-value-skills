---
name: azure-ai
description: 'Integrate Azure AI services. Use when Search indexing or retrieval, Speech recognition, Vision, Translator or Document Intelligence fails at the service endpoint.'
zh_description: "对接或排查 Azure AI Search、Speech、文档智能、翻译及视觉服务。"
version: "1.0.1"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-ai/SKILL.md"
license: "MIT"
tags: ["azure", "ai", "sdk"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Azure AI

## When to use

Use when an application calls an Azure AI service. Identify the exact service, resource
endpoint, deployment or index name, SDK version, API version and authentication mode.

## Workflow

1. Separate the service operation from gateway or general Azure hosting. Capture the
   failing SDK method, status code, correlation ID and sanitized error body.

2. Reproduce with a tiny permitted fixture and the same identity. Keep source files,
   recordings, credentials and sensitive prompts out of diagnostics.

3. Compare endpoint, region and API version with the service's authoritative docs.
   Inspect token audience and data-plane role for authorization failures, and examine
   network routing for timeouts.

4. For retrieval, start with one indexed record and a known term, then test keyword and
   vector behavior separately before combining them. For asynchronous analysis, poll a
   specific operation to a terminal state.

5. Change one variable at a time and verify a representative happy path and a real error
   case. When the failure originates in API Management token policy or routing, use
   `azure-aigateway`.

## Choose the path

| Situation | Action |
| --- | --- |
| Search | Check index schema, dimensions, analyzer and the data-plane operation. |
| Speech | Record region, recognition mode and the safe session or result ID. |
| Document analysis | Check accepted formats, model ID, page limits and terminal job status. |

## Example

If an OCR request returns 403, confirm that the fixture reaches the intended resource
and compare the credential used by the app with an approved test identity. Treat an
exhausted quota, unavailable model and wrong endpoint as separate failure modes.

```text
Service: Document Intelligence
Operation: analyze a one-page synthetic document
Record: HTTP status, request ID, final job state, reported page count
Compare: same fixture with an authorized staging identity
```

## Isolate an empty search result

Create an authorized fixture with a unique synthetic phrase, a known
document key and one filterable field. Keep the client, index, region
and identity fixed while isolating each stage.

| Probe | What to inspect next |
| --- | --- |
| Lookup by key misses | Index selection, ingestion result and visibility delay. |
| Lookup works but the phrase misses | Searchable fields, language analysis and query syntax. |
| Text works but vector search misses | Embedding model, dimensions, vector field and index population. |
| Results vanish only with a filter | Field type, filter value and security trimming for the test identity. |

Keep access restrictions intact. Compare authorized controls using the
same principal and report the first failing operation, including an
empty successful response separately from a failed request.

## Verify the result

- Report the service, region, API version and request ID when available.
- Verify the expected output shape with synthetic or authorized test data.
- Record timeouts, quota and privacy constraints that affect production behavior.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-ai/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Azure AI Services documentation](https://learn.microsoft.com/azure/ai-services/)
