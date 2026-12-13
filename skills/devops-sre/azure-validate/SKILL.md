---
name: azure-validate
description: 'Validate an Azure deployment before execution. Use for azd preflight, Bicep what-if, Terraform plan review, identity checks and environment readiness.'
zh_description: "部署前检查 Azure 项目配置、基础设施计划、权限和运行依赖。"
version: "1.0.1"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-validate/SKILL.md"
license: "MIT"
tags: ["azure", "validation", "deployment"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Azure Validate

## When to use

Use before deployment or when asked for a readiness assessment. Produce concrete
evidence for the selected commit and environment so the deployer can distinguish passed
checks, failures and unknowns.

## Workflow

1. Read `azure.yaml`, the infrastructure entry point, deployment parameters and CI
   workflow. Identify the exact target scope and required provider registrations or
   quotas.

2. Run the repository's local build and validation checks. Check template syntax,
   environment variable names, declared service folders and packaged artifacts.

3. Use Bicep what-if or a Terraform plan at the applicable deployment scope when
   authorized. Inspect creates, updates, replacements and deletes before delivery.

4. Validate identities and dependencies separately. A deployment principal can have
   resource-write rights while the running service still lacks data-plane access.

5. Record the commit, parameter context, expected changes and errors. Re-run affected
   checks after config, parameters or source revision changes.

## Choose the path

| Situation | Action |
| --- | --- |
| Template validation | Checks structure and types. |
| What-if or plan | Shows proposed changes and possible destructive replacements. |
| Readiness test | Confirms runtime dependency access in the target environment when available. |

## Example

For Container Apps, validate the image reference and health path, then check that the
runtime identity can read required secrets. If identity permissions cannot be inspected,
explicitly record that check as unknown.

```bash
az deployment group what-if --resource-group "<test-rg>" --template-file infra/main.bicep
```

## Build a decision from a partial preflight

A staging plan may parse successfully while replacing a database or
leaving the application identity without access. Keep the intended
changes and the evidence about their consequences together.

| Check | Example result | Consequence |
| --- | --- | --- |
| Build | Package digest matches CI | Reuse for this exact artifact. |
| Infrastructure diff | Stateful resource marked for replacement | Identify data owner, migration and recovery plan. |
| Runtime identity | Cannot read the test dependency | Resolve the specific access gap before rollout. |
| Regional quota | Read access missing | Report unknown capacity and the verification still needed. |

Separate blockers from warnings and explain which step each prevents.
Changing a parameter file invalidates the corresponding plan even when
the application commit stays the same. Refresh that evidence before
using it to justify deployment. Keep an assessment request read-only.

When the plan replaces a stateful resource, record whether a recent restore test exists and which dataset it covered.

## Verify the result

- A failed or unknown critical precondition is visible in the decision.
- No secrets are copied into the plan or report.
- Keep quota and policy checks tied to the actual subscription and region.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-validate/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Bicep deployment what-if](https://learn.microsoft.com/azure/azure-resource-manager/bicep/deploy-what-if)
