---
name: lark-apps
description: 'Develop, inspect, and release Feishu Miaoda apps using version-aware lark-cli apps commands and verified app scope.'
zh_description: "用 lark-cli 开发、检查和发布飞书妙搭应用，区分本地开发、云端会话与线上环境。"
version: "1.0.0"
author: "Lark Technologies"
source: "github:larksuite/cli"
source_url: "https://github.com/larksuite/cli/blob/71f8b946f483575999994023b31453eddf8110e8/skills/lark-apps/SKILL.md"
license: "MIT"
tags: ["lark", "miaoda", "workflow"]
created_at: "2026-12-08"
updated_at: "2026-12-08"
quality: 2
complexity: "intermediate"
---

# Feishu Miaoda Apps

## When to use

Use for Feishu Miaoda/Spark hosted apps and creative pages when the task concerns their
code, application settings, releases or runtime diagnostics. Use Lark document, drive
and presentation skills for native file operations.

## Workflow

1. Check `lark-cli apps --help` on the installed CLI and use `lark-cli apps +get --help`
   or the relevant subcommand help. Reuse the authorized user identity and existing app
   ID or page token.

2. Distinguish a local full-stack app, existing Git-backed app, creative HTML page and
   cloud generation session. Choose the user's requested development path and inspect
   the current state before creating resources.

3. For source review, use app details and a scoped listing or read when available. For
   local development, follow the versioned init workflow and verify the working branch
   and environment before editing.

4. Keep dev, preview and online data stores separate. Inspect permissions and
   environment names without exposing secret values. Use a supported preview or dry-run
   for sensitive changes when the command offers it.

5. Resolve the exact revision and publish target before authorized release. Verify
   terminal deployment status, a scoped smoke route and intended access settings after
   release.

## Choose the path

| Situation | Action |
| --- | --- |
| Existing app or creative page | Resolve its ID/token and development mode. |
| Runtime error | Read selected logs, traces and metrics in the correct environment. |
| Release or role change | Verify target, authorized effect and resulting state. |

## Example

For a production latency complaint, get app details and use the installed help to find
the log and metric operations. Read only the requested time range, and keep raw user
data and environment values out of the report.

```bash
lark-cli apps --help
lark-cli apps +get --help
```

## Verify the result

- Record app or page identity, development path and deployment revision.
- Check authorization before publishing, destructive operations, database migrations or
  role changes.
- Report when the currently installed CLI lacks an upstream command.

## References

- [Reviewed upstream](https://github.com/larksuite/cli/blob/71f8b946f483575999994023b31453eddf8110e8/skills/lark-apps/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Lark CLI source](https://github.com/larksuite/cli)
- [Feishu Open Platform](https://open.feishu.cn/)
