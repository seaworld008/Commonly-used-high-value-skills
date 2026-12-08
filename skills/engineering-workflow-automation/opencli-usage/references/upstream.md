# OpenCLI upstream references

Reviewed against [OpenCLI v2.0.3](https://github.com/jackwener/opencli/releases/tag/v2.0.3).

- The official package is `@jackwener/opencli@2.0.3`. An authorized,
  version-pinned local check is `npm exec --package=@jackwener/opencli@2.0.3 -- opencli --version`.
  See the [installation guide](https://github.com/jackwener/opencli/blob/v2.0.3/docs/guide/installation.md)
  and [Browser Bridge guide](https://github.com/jackwener/opencli/blob/v2.0.3/docs/guide/browser-bridge.md)
  for runtime and extension setup. Use installation and extension changes only
  when they are part of the task.
- For page and session controls, inspect the installed command's help first.
  The matching upstream skill is available through
  `opencli skills read opencli-browser -f plain`.
- When a user explicitly requests a reusable adapter, consult the pinned
  [adapter-author skill](https://github.com/jackwener/opencli/blob/v2.0.3/skills/opencli-adapter-author/SKILL.md).
  Adapter tests invoke real commands. Select a fixture or test account
  appropriate to the adapter's effects.
- Maintenance should compare the pinned usage entry and package behavior
  before advancing the provenance checkpoint. The package, CLI and Browser
  Bridge may have separate version numbers.
