# Releases

[简体中文](./RELEASES.md) · [English](./RELEASES.en.md)

This file summarizes the main changes in each release. Full notes for every release are in [`docs/releases/`](./releases/), itemized changes are in [CHANGELOG.md](../CHANGELOG.md), and release packages with checksums are on [GitHub Releases](https://github.com/seaworld008/Commonly-used-high-value-skills/releases).

GitHub Releases keeps the five most recently published releases, including prereleases. [Automatic cleanup](https://github.com/seaworld008/Commonly-used-high-value-skills/actions/workflows/release-retention.yml) removes older releases and their assets after publication. Drafts, Git tags and historical notes remain available.

## Latest Release

**v8.2.0 Four new skills and browser compatibility fixes (2026-12-27)**. Search 331 skills across 16 categories. Adds Swift, Azure cost analysis, Durable Objects and Firestore. [Release notes](./releases/v8.2.0.md) · [Audit](./maintenance-audit-2026-12-27.md)

When upgrading from an older version, use `--prune-retired` to clean up retired skills: it deletes only unchanged copies this installer owns and archives everything else.

```bash
npx github:seaworld008/Commonly-used-high-value-skills install --target codex --prune-retired --dry-run
```

## Recent Releases

- **v8.1.0 Bilingual skill search and portfolio review (2026-12-13)**. Search by task and category. Updated 75 entries and retained all 327 public skill names. [Release notes](./releases/v8.1.0.md) · [Selection guide](./maintenance-audit-2026-12-13.md)

- **v8.0.0 Shared installation (2026-12-08)**. One user-level skill store backs the supported clients, and the repository ships only its canonical skill tree. [Release notes](./releases/v8.0.0.md).

- **v7.3.0 Issue #151 skill curation (2026-12-08)**. Adds 30 reviewed skills for a total of **327 canonical skills across 16 categories**. [Release notes](./releases/v7.3.0.md).

- **v7.2.0 OpenCLI and portfolio maintenance (2026-12-08)**. Adds `opencli-usage` for a total of **297 canonical skills across 16 categories**. Updates DevTools MCP, Modern Web Guidance, Hermes Agent, Graphify, and Claude API. [Release notes](./releases/v7.2.0.md).

- **v7.1.0 actions-speedup ingestion, CI speedup, browser foundation upgrades, and upstream sync (2026-11-29)**: curates and hardens `actions-speedup` (**296 canonical skills / 16 categories**) and ships `pytest-xdist`, `pip` caching, and incremental view/index optimizations cutting GitHub Actions `validate` from `6m02s` to `2m36s` (WSL2 local `203.40s → 41.99s–48.59s`) with exact 3,836 test-name parity; upgrades `agent-browser v0.45.0` (`7/7 current`), `hermes-agent v0.23.5`, `llm-wiki` (`typed-graph.md`), `azure-diagnostics 1.2.16`, and `improve-codebase-architecture v1.3.2`, updates `Jeffallan/claude-skills` paths to `plugin/skills/`, and advances 80+ zero-diff monitoring checkpoints (including `graphify v0.9.123`). [Release notes](./releases/v7.1.0.md).

- [v7.0.1](./releases/v7.0.1.md) (2026-11-25): restores `database-designer` PostgreSQL parent/child RLS membership checks with live PostgreSQL regression coverage, fixes the remaining PR #164 items, enforces LF normalization in `.gitattributes`, and upgrades `agent-browser 0.44.0`, `chrome-devtools-mcp 1.14.0`, `modern-web-guidance 1.0.2`, and `hermes-agent v0.23.4`.

- [v7.0.0](./releases/v7.0.0.md) (2026-11-23): merged and retired 4 overlapping skills, added 5 curated high-value skills, and upgraded 295 canonical skills.

- [v6.2.0](./releases/v6.2.0.md) (2026-11-18): combined the v6.1.0 audit and updated `agent-browser` 0.43.0, DevTools, and Playwright guidance with priority browser-foundation tracking.

- [v6.1.0](./releases/v6.1.0.md) (2026-11-17): incorporated into v6.2.0; historical review evidence is retained.

- [v6.0.0](./releases/v6.0.0.md) (2026-11-04): retired three duplicate entrypoints, retained 293 skills, and updated triggers, tool discovery and upstream checks.

- [v5.0.0](./releases/v5.0.0.md) (2026-10-27): completes the full portfolio curation and adds `shadcn`, `security-model`, and `remotion-video`; `self-improving-agent` moves to `reflect-learn`.
- [v4.3.0](./releases/v4.3.0.md) (2026-10-24): updates 4 curated skills and upgrades how behavior changes and wording tweaks are verified.
- [v4.1.0](./releases/v4.1.0.md) (2026-10-16): updates engineering methods, Lark tasks and charts, AKS readiness checks, and Neon search guidance, and fixes offline HTML report updates on macOS.
- [v4.0.0](./releases/v4.0.0.md) (2026-10-12): fixes CodeQL findings, adds a zero-open-Code-Scanning-alerts release gate, and replaces the old executable with a safer offline HTML renderer.
- [v3.3.0](./releases/v3.3.0.md) (2026-10-12): adds Go profiling, benchmarking, and observability, plus architecture deepening, HTML reports, animated topology panels, and Azure diagnostics.
- [v3.2.0](./releases/v3.2.0.md) (2026-10-04): adds the `grill-me` plan stress test and completes a full source-maintenance pass.

Earlier releases are listed in [CHANGELOG.md](../CHANGELOG.md).
