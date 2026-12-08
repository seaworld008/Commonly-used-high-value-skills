---
name: azure-aigateway
description: 'Configure and verify Azure API Management as an AI gateway for model routing, token budgets, identity, and observability.'
zh_description: "配置 Azure API Management 的模型路由、令牌限额、身份和监控。"
version: "1.0.0"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-aigateway/SKILL.md"
license: "MIT"
tags: ["azure", "api-management", "ai-gateway"]
created_at: "2026-12-08"
updated_at: "2026-12-08"
quality: 2
complexity: "intermediate"
---

# Azure AI Gateway

## When to use

Use when a model API or approved tool is served through Azure API Management. Identify
the APIM instance, gateway tier, API operation, model deployments and identity boundary.

## Workflow

1. Inventory the gateway config and backend model mapping. Check endpoint, credential
   type, managed identity permissions, and gateway API version.

2. Test the authorized backend with a synthetic request, then repeat through APIM.
   Compare request IDs, status, latency and response shape.

3. Choose routing policy, timeouts, token budgets and retry behavior per operation.
   Preserve streaming semantics when the client relies on them.

4. Decide where quotas and content policies apply by tenant, team, deployment or API
   key. Treat prompts and model output as private payloads and avoid logging them by
   default.

5. Use a staging revision for policy changes. Validate fallback only among approved
   deployments with compatible models, data locations and API behavior.

## Choose the path

| Situation | Action |
| --- | --- |
| 429 from backend | Inspect backend quota and retry headers. |
| 429 from gateway | Inspect APIM policy key, limit and evaluation scope. |
| Bad gateway or timeout | Verify identity, deployment endpoint and stream handling. |

## Example

If introducing a token quota, replay an approved synthetic workload below and above the
configured budget and verify both response behavior and attribution metrics per caller.

```text
Operation: model inference through the staging APIM revision
Below configured quota: healthy response with expected schema
Above quota: gateway rejection with the expected policy attribution
Streaming client: first chunk, cancellation, clean end of stream
```

## Verify the result

- Record model deployment versions and policy revisions.
- Validate a healthy streaming response if streaming is enabled.
- Prove rollback to the previous API revision and record remaining cost assumptions.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-aigateway/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [AI gateway in Azure API Management](https://learn.microsoft.com/azure/api-management/genai-gateway-capabilities)
