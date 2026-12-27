# 版本动态

[简体中文](./RELEASES.md) · [English](./RELEASES.en.md)

本文件汇总各版本的主要变化。每个版本的完整说明见 [`docs/releases/`](./releases/)，逐条变更见 [CHANGELOG.md](../CHANGELOG.md)，发布包与校验文件见 [GitHub Releases](https://github.com/seaworld008/Commonly-used-high-value-skills/releases)。

GitHub Releases 按发布时间保留最近 5 个已发布版本，包含预发布版。发布后[自动清理](https://github.com/seaworld008/Commonly-used-high-value-skills/actions/workflows/release-retention.yml)更早的 Release 和附件，保留草稿、Git 标签和仓库内的历史说明。

## 最新版本

**v8.2.0 四项新技能与浏览器兼容性修复（2026-12-27）**。新增 Swift、Azure 费用分析、Durable Objects 和 Firestore，现有 16 类、331 个技能。[发布说明](./releases/v8.2.0.md) · [审查记录](./maintenance-audit-2026-12-27.md)

从旧版本升级时，可用 `--prune-retired` 清理已退役的技能：只删除由本安装器安装且未改动过的副本，其余一律归档保留。

```bash
npx github:seaworld008/Commonly-used-high-value-skills install --target codex --prune-retired --dry-run
```

## 近期版本

- **v8.1.0 中英文技能搜索与全仓审查（2026-12-13）**。新增只读搜索，优化 75 个入口，保留全部 327 个技能。[发布说明](./releases/v8.1.0.md) · [选型指南](./maintenance-audit-2026-12-13.md)

- **v8.0.0 一次安装，多客户端共享（2026-12-08）**。默认同步到用户共享目录，各客户端读取同一份技能；仓库收敛为单一规范技能树。[发布说明](./releases/v8.0.0.md)。

- **v7.3.0 Issue #151 精选技能（2026-12-08）**。新增 30 个精选技能，总计 **327 个规范技能 / 16 分类**，覆盖 Azure、Prisma、UI、HyperFrames、飞书妙搭和工程工作流。[发布说明](./releases/v7.3.0.md)。

- **v7.2.0 OpenCLI 与技能库维护（2026-12-08）**。新增 `opencli-usage`，总计 **297 个规范技能 / 16 分类**。更新 DevTools MCP、Modern Web Guidance、Hermes Agent、Graphify 和 Claude API。[发布说明](./releases/v7.2.0.md)。

- **v7.1.0 actions-speedup 接入与 CI 提速、浏览器基础能力升级及全仓技能同步（2026-11-29）**：收录并安全加固 `actions-speedup`（规范技能增至 **296 个 / 16 分类**）且落地 `pytest-xdist`、`pip` 缓存与视图/索引热路径优化（`validate` 作业 `6m02s → 2m36s`、WSL2 本地 `203.40s → 41.99s–48.59s`，3,836 测试名 100% 一致）；升级 `agent-browser v0.45.0`（`7/7 current`）、`hermes-agent v0.23.5`、`llm-wiki`（`typed-graph.md`）、`azure-diagnostics 1.2.16`、`improve-codebase-architecture v1.3.2`，修复 `Jeffallan/claude-skills` 路径迁移并推进 80+ 项监控检查点（含 `graphify v0.9.123`）。[发布说明](./releases/v7.1.0.md)。

- [v7.0.1](./releases/v7.0.1.md)（2026-11-25）：补全 `database-designer` PostgreSQL RLS 父子表成员校验与真实 PostgreSQL 回归测试，修复 PR #164 其余 3 处示例问题并加固 `.gitattributes`，升级 `agent-browser 0.44.0`、`chrome-devtools-mcp 1.14.0`、`modern-web-guidance 1.0.2` 与 `hermes-agent v0.23.4`。

- [v7.0.0](./releases/v7.0.0.md)（2026-11-23）：合并退役 4 项重叠入口，精选入库 5 项高价值技能，移除通用模板并提升至 295 个规范技能。

- [v6.2.0](./releases/v6.2.0.md)（2026-11-18）：合并 v6.1.0 全量审查成果，更新 `agent-browser` 0.43.0、DevTools 与 Playwright 指引，并建立浏览器基础能力优先检查机制。

- [v6.1.0](./releases/v6.1.0.md)（2026-11-17）：已合并进 v6.2.0；历史审查记录保留。

- [v6.0.0](./releases/v6.0.0.md)（2026-11-04）：精简三个重复入口，保留 293 个技能，更新触发描述、工具发现及上游检查。

- [v5.0.0](./releases/v5.0.0.md)（2026-10-27）：完成全量策展，新增 `shadcn`、`security-model`、`remotion-video`；`self-improving-agent` 迁移为 `reflect-learn`。
- [v4.3.0](./releases/v4.3.0.md)（2026-10-24）：更新 4 个精选技能，升级行为改动与文字微调的验证流程。
- [v4.1.0](./releases/v4.1.0.md)（2026-10-16）：更新工程方法、飞书任务与图表、AKS 就绪检查和 Neon 检索指南，修复 macOS 离线 HTML 报告更新。
- [v4.0.0](./releases/v4.0.0.md)（2026-10-12）：修复 CodeQL 发现，新增“零开放 Code Scanning 告警”发布门禁，用更安全的离线 HTML 渲染器替换旧可执行文件。
- [v3.3.0](./releases/v3.3.0.md)（2026-10-12）：新增 Go 性能分析、基准测试与可观测性，架构深化、HTML 报告、动画拓扑面板和 Azure 诊断。
- [v3.2.0](./releases/v3.2.0.md)（2026-10-04）：新增 `grill-me` 计划压力测试，完成全量来源维护。

更早的版本见 [CHANGELOG.md](../CHANGELOG.md)。
