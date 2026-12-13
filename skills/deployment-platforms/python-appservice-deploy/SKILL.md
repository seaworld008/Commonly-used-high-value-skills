---
name: python-appservice-deploy
description: 'Ship Python code to Linux Azure App Service. Use for Flask, Django or FastAPI builds, startup commands, deployment slots and post-deploy smoke tests.'
zh_description: "将 Python 应用代码部署到 Azure App Service，并验证构建、启动和健康状态。"
version: "1.0.1"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/6ba8673946c3571c5b0dcf51fe0422cc26d2ada6/skills/azure-appservice-deploy/SKILL.md"
license: "MIT"
tags: ["azure", "app-service", "python"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Python Appservice Deploy

## When to use

Use for a code-only Python App Service deployment using the service's native
build/deploy path. Confirm the app or slot already exists and matches the runtime
described by the project.

## Workflow

1. Identify Flask, Django, FastAPI or the actual app type, supported Python stack
   version, importable entrypoint and dependencies. Run the app locally in a clean
   environment.

2. Build an artifact rooted at the project's import and dependency files. Exclude
   `.env`, virtual environments, caches, credentials and unrelated files.

3. Inspect existing App Service build settings and startup configuration for the
   intended deployment path. Preserve deployment slots and use the project's established
   CI runner when present.

4. Deploy only the selected revision to the authorized app or slot. Wait for build and
   runtime startup independently, and inspect sanitized logs if either phase fails.

5. Check an app-specific health route and a representative harmless request. If a
   production slot swap is authorized, confirm the slot settings and rollback path
   first.

## Choose the path

| Situation | Action |
| --- | --- |
| Import error after startup | Check artifact root, installed dependencies and startup module. |
| Build succeeds but no routing | Check listening port, process startup and reverse-proxy path. |
| Infrastructure also required | Plan provisioning separately from this code-only operation. |

## Example

For a FastAPI service in `app/main.py`, verify the ASGI application imports in the build
environment. Compare startup settings with the installed App Service stack, then smoke
test a staging slot.

```bash
az webapp config show --resource-group "<test-rg>" --name "<app>" --slot staging --query linuxFxVersion
```

## Separate a failed deployment from a failed startup

Inspect the deployed package layout before changing the startup command.
A monorepo archive can place the service one directory below the expected
working directory. Check the runtime version, dependency installation
log and actual module path inside the selected service.

| Evidence | Next check |
| --- | --- |
| Build fails before installing dependencies | Confirm the manifest is in the build context and compatible with the runtime. |
| Build succeeds and import fails | Reproduce the import from the same working directory in a clean environment. |
| Process starts but requests fail | Compare the listening configuration, configured route and startup logs. |
| Staging works and production fails | Compare slot-specific bindings and identities without exposing their values. |

Verify the revision on the target slot. Creating a hosting plan or
moving production traffic expands the effect of a code-only deployment.

## Verify the result

- Verify artifact SHA or deployment ID and target slot.
- Confirm runtime version and startup process, then test healthy and error routes.
- Keep cloud credentials and connection strings out of package contents and logs.

The upstream guide now covers multiple runtimes under
[`azure-appservice-deploy`](https://github.com/microsoft/azure-skills/blob/6ba8673946c3571c5b0dcf51fe0422cc26d2ada6/skills/azure-appservice-deploy/SKILL.md).
This entry keeps the Python code-only contract and its original licensed source.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/python-appservice-deploy/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Python on Azure App Service](https://learn.microsoft.com/azure/app-service/configure-language-python)
