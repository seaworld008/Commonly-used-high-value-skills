---
name: azure-compliance
description: 'Assess Azure governance. Use when reviewing Azure Policy assignments, exemptions, scoped compliance evidence or Key Vault expiration risk.'
zh_description: "核对 Azure 策略与配置合规状态，并审查 Key Vault 到期信息。"
version: "1.0.1"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-compliance/SKILL.md"
license: "MIT"
tags: ["azure", "compliance", "security"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Azure Compliance

## When to use

Use when the task requests a defensive assessment of an Azure environment. Establish
subscriptions, resource groups, data handling restrictions and the compliance baseline.

## Workflow

1. Gather read-only resource inventory, effective policy assignments and exemptions.
   Record the exact collection scope, account role and time before interpreting missing
   results.

2. Use an approved Azure assessment tool such as Azure Quick Review where appropriate.
   Inspect current tool options and expected outbound or output behavior before
   execution.

3. Review Key Vault expiration metadata only. Keep secret and certificate key material
   outside reports, scans and terminal transcripts.

4. Compare observed configuration with the chosen control. Mark unsupported resources
   and inaccessible scopes as unknown or untested, and separate platform facts from risk
   interpretation.

5. Prioritize findings by exposure, impact and owner. Provide a proposed mitigation and
   verification method. Apply changes only when that remediation is within scope.

## Choose the path

| Situation | Action |
| --- | --- |
| Definite noncompliance | Show the control and resource evidence with the minimum safe identifier. |
| Exception | Confirm owner, expiry and applicability. |
| Unknown | Record query failure or missing access without inventing a pass. |

## Example

For a certificate approaching expiry, check its policy, expiration timestamp and owner.
Confirm whether automatic rotation is configured without fetching certificate keys, and
allow the owner to plan a staged replacement.

```bash
az policy assignment list --scope "/subscriptions/<subscription-id>" --output table
az keyvault secret list --vault-name "<test-vault>" --query "[].{name:name,expires:attributes.expires}"
```

## Reconcile a policy result with inventory

For an expiration review, select a scope and a UTC observation time.
Collect identifiers, expiration metadata and evaluation timestamps only.
Record the assignment scope, inherited exclusions and exemption expiry
before comparing policy results with a resource inventory.

| Observation | Classification |
| --- | --- |
| Resource exists but the identity cannot read its metadata | Coverage unknown. Record which permission was missing. |
| Evaluation predates a rotation | Stale evidence. Compare the current version and evaluation time. |
| Scoped exemption is active | Record its owner, expiry and affected requirement separately. |
| Secret is past expiry | Identify consumers and propose an owner and recovery check. |

Reconcile totals against the visible population, including resources with
unknown status. Avoid treating missing rows as compliant. An assessment
does not grant permission to fetch secret values, rotate keys or change
policy assignments.

Compare exempt, compliant, noncompliant and unevaluated totals using the same resource scope and observation window.

## Verify the result

- Record assessment scope, baseline version and tool version.
- Indicate any missing subscriptions, resource types, or private metadata access.
- Keep findings reproducible by an authorized operator with sanitized query evidence.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-compliance/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Azure Quick Review](https://azure.github.io/azqr/)
- [Azure Policy documentation](https://learn.microsoft.com/azure/governance/policy/)
