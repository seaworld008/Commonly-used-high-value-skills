---
name: azure-prepare
description: 'Prepare an Azure Developer CLI project with azure.yaml, infrastructure, environment wiring, and a deployment plan.'
zh_description: "为 azd 项目准备 azure.yaml、基础设施、环境配置和部署计划。"
version: "1.0.0"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-prepare/SKILL.md"
license: "MIT"
tags: ["azure", "azd", "infrastructure"]
created_at: "2026-12-08"
updated_at: "2026-12-08"
quality: 2
complexity: "intermediate"
---

# Azure Prepare

## When to use

Use when the project already contains `azure.yaml` or the user chose Azure Developer CLI
(`azd`). Inspect the service layout and infrastructure conventions before generating
anything.

## Workflow

1. Map each app to its language, build context, start command, listening port, health
   endpoint and environment inputs. Check whether infrastructure already exists.

2. Record the intended tenant, subscription, environment and region. Reuse existing
   resources when appropriate and distinguish reused resource IDs from resources the
   project will own.

3. Select the runtime and define `azure.yaml` services consistently with the actual
   folders and infrastructure output names. Keep environment values and cloud
   credentials outside tracked config.

4. Create or adjust Bicep or Terraform using the existing toolchain. Include identity,
   access, diagnostics and outputs needed by the application. Document unresolved values
   before moving on.

5. Produce a deployment plan with resource ownership, expected writes, validation
   commands and rollback. Hand the prepared project to `azure-validate`, then
   `azure-deploy` when execution is in scope.

## Choose the path

| Situation | Action |
| --- | --- |
| Existing azd service | Patch its service definition and infrastructure in place. |
| Python App Service code-only | Use `python-appservice-deploy`. |
| Cross-cloud workload | Discover and plan with `azure-cloud-migrate` first. |

## Example

For an API under `services/api`, use that directory as the service build context, verify
its health endpoint against the container, and pass the managed resource endpoint
through an infrastructure output rather than a hard-coded URL.

```yaml
# Illustrative azure.yaml service entry. Adapt to a real project.
name: checkout
services:
  api:
    project: ./services/api
    language: js
    host: containerapp
```

## Verify the result

- Confirm all service references resolve to real paths and the locally built app can
  start.
- Verify every proposed cloud resource has an owner, dependency and required output.
- List any decisions or inputs needed for preflight without sending credentials.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-prepare/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Azure Developer CLI project configuration](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
