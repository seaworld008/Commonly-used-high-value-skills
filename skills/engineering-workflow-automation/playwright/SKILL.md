---
name: playwright
description: 'Automate a browser with Playwright CLI or MCP. Use for interactive navigation, form filling, snapshots, downloads and UI troubleshooting. For a reusable test suite use playwright-pro.'
zh_description: "使用 Playwright CLI 或 MCP 操作网页、填写表单、抓取快照、下载和排查界面问题。"
version: "1.0.6"
author: "OpenAI contributors; local curators"
source: "https://github.com/openai/skills"
source_url: "https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/playwright/SKILL.md"
license: "Apache-2.0"
tags: ["automation", "playwright", "workflow"]
created_at: "2026-03-04"
updated_at: "2026-12-27"
quality: 4
complexity: "intermediate"
---

# Playwright CLI Skill

Drive a real browser using an already available, supported `playwright-cli` or
host browser capability. Match the commands and documentation to that version.
Treat this skill as CLI-first automation. Do not pivot to `@playwright/test` unless the user explicitly asks for test files.

## Capability Discovery

`@playwright/cli` and `@playwright/mcp` are different packages and interfaces.
The reviewed [Playwright MCP 0.0.88](https://github.com/microsoft/playwright-mcp/releases/tag/v0.0.88)
requires Node.js 20 or later. Verify the installed npm package separately
from the Playwright engine identifier returned by MCP initialization.

- After a tab crash, 0.0.88 keeps the named isolated context. Reacquire
  the page snapshot and verify the active identity before resuming a write.
- HTTP and SSE clients get separate subdirectories for generated snapshots,
  screenshots and logs. Follow the returned artifact path. Traces still
  share a location and stdio output paths are unchanged. Keep client output
  roots separate when isolation matters.
- For an existing extension session, check extension 0.7.0 compatibility.
  With a token and explicit `--session-name`, `--resume-session` needs a
  unique free gray group of that name. Check for a new blank tab on a miss.
- Browser sharing with the dashboard or other clients requires `--bind`.
  Leave sharing off unless requested. `--close-tabs-on-disconnect` can
  close user-selected extension tabs. For a single task-owned tab use
  `browser_tabs` with `action: "close"`. `browser_close` closes all tabs.
- `browser_find` includes context around a match. For "Save draft", choose
  the ref on the named button, even if a parent ref appears first. Pass
  that ref as `target` to `browser_click` when the schema supports it.
  Verify the resulting label or stored value. A successful click and a
  snapshot with no changes may mean the wrong element received the event.
- With `--caps=network`, scope `browser_route` to a fixture. Inspect hit counts
  and errors via `browser_route_list`, then remove the test route. Avoid
  redirecting authenticated traffic to a different upstream.
- Downloads preserve collision-safe filenames. On Linux ARM64 the MCP
  browser installer is `npx @playwright/mcp@0.0.88 install-browser chrome`.
  Use only for an authorized install. Native plugins have their own lifecycle.
  Keep refs and session handles within the selected backend.

Check the project's installed CLI and the host's browser tools before choosing
an execution path. Missing `npx` alone is not a reason to stop all work. If a
dependency must be acquired, reuse existing installation authorization, choose
a compatible fixed version and an isolated local runner; do not install globally
as a loading side effect. Without browser capability, complete independent static
work and state which browser acceptance checks were not run.

## Skill path (set once)

```bash
PWCLI="/absolute/path/to/verified/installed/playwright-cli"
```

Resolve `PWCLI` from the selected installed CLI; keep host environment variables
unchanged. Resolve any bundled helper from the actual loaded skill directory.

## Quick start

Use the verified installed CLI selected above:

```bash
"$PWCLI" open https://playwright.dev --headed
"$PWCLI" snapshot
"$PWCLI" click e15
"$PWCLI" type "Playwright"
"$PWCLI" press Enter
"$PWCLI" screenshot
```

Use only commands supported by that CLI version. Installation, if necessary,
is a separate scoped dependency change under existing authorization.

## Core workflow

1. Open the page.
2. Snapshot to get stable element refs.
3. Interact using refs from the latest snapshot.
4. Re-snapshot after navigation or significant DOM changes.
5. Capture artifacts (screenshot, pdf, traces) when useful.

Minimal loop:

```bash
"$PWCLI" open https://example.com
"$PWCLI" snapshot
"$PWCLI" click e3
"$PWCLI" snapshot
```

## When to snapshot again

Snapshot again after:

- navigation
- clicking elements that change the UI substantially
- opening/closing modals or menus
- tab switches

Refs can go stale. When a command fails due to a missing ref, snapshot again.

## Recommended patterns

### Form fill and submit

```bash
"$PWCLI" open https://example.com/form
"$PWCLI" snapshot
"$PWCLI" fill e1 "user@example.com"
"$PWCLI" fill e2 "password123"
"$PWCLI" click e3
"$PWCLI" snapshot
```

### Debug a UI flow with traces

```bash
"$PWCLI" open https://example.com --headed
"$PWCLI" tracing-start
# ...interactions...
"$PWCLI" tracing-stop
```

### Multi-tab work

```bash
"$PWCLI" tab-new https://example.com
"$PWCLI" tab-list
"$PWCLI" tab-select 0
"$PWCLI" snapshot
```

## Wrapper script

The bundled `scripts/playwright_cli.sh` actually executes
`npx --yes --package @playwright/cli playwright-cli`: it may download an unpinned
package even for `--help`. It preserves explicit `--session` or injects
`PLAYWRIGHT_CLI_SESSION`, but does not enforce a fixed dependency version.
Use an existing verified CLI directly; use a separately pinned local invocation
only when acquisition is authorized. Do not treat the wrapper as an offline or
version-locked runner. For the selected CLI:

```bash
"$PWCLI" --help
```

Keep the session and fresh-snapshot loop with the selected supported runner.

## References

Open only what you need:

- CLI command reference: `references/cli.md`
- Practical workflows and troubleshooting: `references/workflows.md`

## Guardrails

- Always snapshot before referencing element ids like `e12`.
- Re-snapshot when refs seem stale.
- Prefer explicit commands over `eval` and `run-code` unless needed.
- When you do not have a fresh snapshot, use placeholder refs like `eX` and say why; do not bypass refs with `run-code`.
- Use `--headed` when a visual check will help.
- When capturing artifacts in this repo, use `output/playwright/` and avoid introducing new top-level artifact folders.
- Default to CLI commands and workflows, not Playwright test specs.
