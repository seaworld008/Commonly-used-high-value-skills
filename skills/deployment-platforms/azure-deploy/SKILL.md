---
name: azure-deploy
description: 'Deploy an already-prepared Azure application using its verified azd, Bicep, or Terraform workflow.'
zh_description: "使用已验证的 azd、Bicep 或 Terraform 工作流部署已准备好的 Azure 应用。"
version: "1.0.0"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-deploy/SKILL.md"
license: "MIT"
tags: ["azure", "deployment", "iac"]
created_at: "2026-12-08"
updated_at: "2026-12-08"
quality: 2
complexity: "intermediate"
---

# Azure Deploy

## When to use

Use for an authorized deployment of an existing project. Read the execution plan and
preflight output. Identify which command changes infrastructure, which command ships app
code, and which commit will be deployed.

## Workflow

1. Verify the current tenant, subscription, resource group, environment and artifact
   commit. Match these to the validated plan before invoking cloud writes.

2. Prefer the project's established CI/CD entry point when the deployment normally runs
   there. Reuse its workload identity, immutable artifact and deployment history.

3. Use the narrow operation: `azd deploy` for application code when resources are
   already in place, `azd up` when provisioning and deploy are both intended, or the
   reviewed IaC deployment path when applicable.

4. Follow the operation to a terminal state. If the CLI loses its connection, inspect
   the Azure deployment and application status before retrying any writes.

5. Check availability and the intended revision after success. When validation fails,
   report the affected component and recover according to the reviewed plan.

## Choose the path

| Situation | Action |
| --- | --- |
| Missing project setup | Use `azure-prepare`. |
| Unverified or stale plan | Use `azure-validate` against the exact commit and environment. |
| Production regression | Verify blast radius, then use the recorded rollback method within the task's authorization. |

## Example

For an already provisioned staging app, deploy the validated artifact and check a
non-mutating health route. Verify the service reports the intended revision and observe
its deployment status before treating log silence as success.

```bash
az account show --query "{tenant:tenantId,subscription:id}" --output json
azd env list
azd deploy --help
```

## Verify the result

- Record target, deploy command or CI run, deployment ID and application revision.
- Confirm startup, health and one representative request with safe input.
- Document partial operations and whether a retry or rollback is still pending.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-deploy/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Azure Developer CLI deployments](https://learn.microsoft.com/azure/developer/azure-developer-cli/overview)
