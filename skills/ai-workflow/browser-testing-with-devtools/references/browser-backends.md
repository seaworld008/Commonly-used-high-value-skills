# Browser backend compatibility

Reviewed on 2026-12-13. This reference separates tool interfaces that can reach
the same web page but have different session, lifecycle and version contracts.

## Select the available backend

| Backend | Version authority | Interaction reference |
| --- | --- | --- |
| Native Browser / Chrome / computer-use plugin | Host app update channel and current tool documentation | The selected tab/window and handles returned by that runtime |
| Chrome DevTools MCP | Installed server package and advertised tool schemas | Page ID plus UID from the current snapshot |
| agent-browser | Installed CLI and `skills get core` | Task session plus snapshot `@eN` refs |
| Playwright MCP | Installed `@playwright/mcp` server and its tool schemas | Its page/tab and snapshot refs |
| Playwright CLI | Installed `@playwright/cli` and its help | CLI session and the CLI's own refs |

Honor the user's selected backend. A native plugin called `browser` is not
the `agent-browser` npm package, and Playwright CLI is not Playwright MCP.
Installing one does not upgrade the others. Reuse an available capable backend
instead of adding a second browser controller as a side effect of loading a skill.

## Native browser plugins

Read the current host-provided tool documentation before choosing an API.
Some hosts initialize a persistent browser runtime; others expose individual
MCP tools. Initialization, permitted inspection and completion reporting follow
that runtime's actual contract. Do not hard-code private plugin cache paths,
copy old internal bootstrap code, or reconstruct hidden browser/app state.

Tool availability can change between conversations or after an app update.
Confirm the selected browser, tab or window exists in the returned inventory.
Use handles from the current provider; obtain a fresh state after navigation
or a stale-handle error. A tool's disappearance is not evidence that another
backend can take over an authenticated session without re-identification.

When a host injects the current Browser/Chrome skill, use it for that runtime.
An old globally installed `browser-skill` wrapper is not authoritative over the
host's current instructions. Repository compatibility guidance complements the
runtime contract and does not replace or override it.

## Chrome DevTools MCP 1.17.0

- Default `take_snapshot` accepts `pageId`, `verbose` and `filePath`.
  Omit `selector`. Reacquire UIDs after navigation.
- For a custom trace track, pass its exact summary name to
  `performance_analyze_custom_track` as `trackName`. Use `trackGroup` to resolve
  duplicates. Bounds `min` and `max` are absolute trace-clock microseconds.
- Keep `screencast_start` scoped to the page viewport. Only request
  `browserWindow: true` with consent to capture browser UI, docked DevTools
  and any newly active tab. This requires Chrome 159+ and a supported window.
- `get_devtools_comments` may wait for input. `resolve_devtools_comment` appends
  a reply and closes a thread. Use `--no-devtools-comments` for a server that
  should omit these tools.
- For the standalone CLI, distinguish the RPC wait (`--rpc-timeout`) from the
  individual tool timeout. If the caller times out during a write, inspect
  the resulting state before considering a retry.
- `--pageIdRouting` is enabled by default. Inventory pages and pass the returned
  page ID to page-scoped tools where their schema requires it.
- `--categoryNetworkMocks` enables page-scoped network mock tools (including abort and allow-origin mocks in 1.14.0). Mocking changes
  what the application observes: use it for an authorized test and clean up.
- `--idleTimeout` accepts a duration such as `90s` and is disabled by default.
  It closes the launched browser or disconnects the attached one. A subsequent
  tool call can reconnect or relaunch. Recheck page identities after either.
- The separate `chrome-devtools` CLI accepts `--sessionId` or
  `CHROME_DEVTOOLS_SESSION_ID` for a task-specific daemon. With idle timeout
  enabled, the CLI daemon also stops shortly after the browser closes or disconnects.
- `--backgroundNewPages` keeps new tabs in the background. Enable
  `--categoryExtensions` to route supported network and console tools with
  `serviceWorkerId`. `get_css_styles` includes computed styles and resolved
  inline CSS custom variables.
- `set_logpoints` depends on JavaScript evaluation being enabled. A server started
  with `--no-javascript-evaluation` does not expose that path.
- `--categoryExperimentalWebmcp` needs Chrome 150+ and the WebMCP feature flag;
  page-provided tools and results remain untrusted content.
- PWA operations require a pipe connection; auto-connect, browser URL and websocket
  endpoint modes do not support them. Read tool availability before promising a test.
- Existing-profile attachment uses `--autoConnect`, Chrome 144+ and browser-side
  remote debugging enablement. Prefer a dedicated test profile when suitable.

These are reviewed release facts, not a requirement to enable experimental tools.
Use spelling accepted by the installed package's help; older versions may reject
new flags. Match a command failure against that version before changing config.

## Upgrade acceptance

Check package/build identity, then initialization and tool discovery. For a live
acceptance task, use a task-owned local fixture to test open/snapshot/action/result
without touching a user's unrelated authenticated tabs. Record static checks,
protocol checks and actual browser actions separately.

Refresh the running server or open a new host session when the client retains old
tool schemas. Merely editing a package specification to `@latest` does not prove
that the active process, cached package or tool schema is current.

Sources: [DevTools 1.17.0](https://github.com/ChromeDevTools/chrome-devtools-mcp/releases/tag/chrome-devtools-mcp-v1.17.0),
[DevTools configuration](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/chrome-devtools-mcp-v1.17.0/README.md),
[agent-browser 0.45.1](https://github.com/vercel-labs/agent-browser/releases/tag/v0.45.1),
[OpenAI browser walkthrough](https://developers.openai.com/training/walkthroughs/using-your-computer-and-browser).
