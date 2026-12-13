---
name: azure-prepare
description: 'Prepare an Azure Developer CLI (azd) project. Use when creating azure.yaml, mapping service folders or wiring infrastructure outputs.'
zh_description: "为 azd 项目准备 azure.yaml、基础设施、环境配置和部署计划。"
version: "1.0.1"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-prepare/SKILL.md"
license: "MIT"
tags: ["azure", "azd", "infrastructure"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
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
   commands and rollback. For preflight use the checks in `azure-validate` when available.
   Continue through deployment only within the requested scope.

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

## Check a monorepo service map

Given a frontend and a worker that share a library, resolve every service
path relative to the actual project definition. Compare the build context
with imports, workspace dependencies and files excluded from packaging.
A build that succeeds from the workspace root can fail in isolation.

| Service | Input to trace | Evidence |
| --- | --- | --- |
| Frontend | Public API base URL | Confirm the setting is available at the build or runtime stage that consumes it. |
| Worker | Queue endpoint | Match the infrastructure output and workload identity to the intended environment. |
| Shared library | Workspace package | Verify that packaging includes its compiled output or build dependency. |

Keep unresolved bindings visible in the plan. Preparation can finish with
a reproducible local build and an explicit list of remote checks still
needed, without provisioning anything.

## Verify the result

- Confirm all service references resolve to real paths and the locally built app can
  start.
- Verify every proposed cloud resource has an owner, dependency and required output.
- List any decisions or inputs needed for preflight without sending credentials.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-prepare/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Azure Developer CLI project configuration](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
