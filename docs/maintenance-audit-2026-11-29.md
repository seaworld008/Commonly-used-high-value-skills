# 2026-11-29 技能收录、CI 提速与全仓维护报告

本次维护在 `v7.0.1`（`37cd048e`）与双语 README 常青化合并（[PR #167](https://github.com/seaworld008/Commonly-used-high-value-skills/pull/167)，`0bf9446e`）基础上分阶段推进：一方面在独立加速分支提交并合并 [PR #168](https://github.com/seaworld008/Commonly-used-high-value-skills/pull/168)（`f4515647`），完成 `actions-speedup` 技能收录、4 轮 Codex 审阅打磨与 GitHub Actions CI / 本地全量门禁提速；另一方面在隔离工作分支 `codex/skills-sync-20261129` 完成浏览器基础能力升级、全仓活跃上游同步与检查点推进，并合入最新 `main` 刷新至 **296 个规范技能 / 16 个分类**，形成可复现的 `v7.1.0` 发行版本。

## 核心工作流与门禁提速（PR #168 & PR #167）

1. **新增技能 `actions-speedup`（`295 → 296` 规范技能）**：
   - 基于 [`yuwen-cool/actions-speedup@58ff99879eb3644566889831caf056f016bb3888`](https://github.com/yuwen-cool/actions-speedup/tree/58ff99879eb3644566889831caf056f016bb3888)（MIT）收录为 Provenance v2 `overlay` 技能 [`skills/engineering-workflow-automation/actions-speedup/`](../skills/engineering-workflow-automation/actions-speedup/SKILL.md)（9 个托管文件，含 `LICENSE.txt`、`SKILL.md` 202 行、`references/checklist.md`、`references/code-layer.md` 及 5 个 Python 脚本 `ci_diagnose.py`、`ci_profile.py`、`workflow_scan.py`、`test_times.py`、`test_scripts.py`），并同步生成 `openclaw-skills/actions-speedup/`。
   - 按 CodeQL `security-extended` 与跨平台安全边界完成加固（消除潜在 ReDoS 回溯正则、禁用 `shell=True`、限定日志输出目录与 symlink 拒绝），并回写本仓实战（dogfooding）改进：`workflow_scan.py` 新增 `push-concurrency-drop` 与引号/无安装环境过滤、`ci_diagnose.py` 支持复合包装步骤 `subcommand_timings()` 与无成功运行时的静态扫描。
   - 合并前针对 `chatgpt-codex-connector` 提出的 4 轮共 6 项 P2 审阅意见逐轮修复并通过 `@verifier` 独立复验（`d298f964` → `f8c83877` → `ceb5cd05` → `85bd62c5` → `80b5e010`）：补全 `test_times.py` 零总耗时保护、按日志文件先合并 `setup`/`call`/`teardown` 耗时再求中位数、按 `(job, step)` 与 `##[group]Run ` 边界隔离 npm workspace 状态、保留含空格参数化 pytest nodeid、`ci_diagnose.py` 在 `chains` 为空时继续执行静态扫描以及在 `gh_log()` 中保留并消歧 step 身份。`test_scripts.py` 扩展至 **25 项单元测试全部通过**，最终提交 `80b5e010` 的 Codex Review 状态为 `completed`（`has_any_findings: false`, `has_unresolved_findings: false`）。
2. **GitHub Actions CI 与本地校验流水线实测提速（0 删减测试）**：
   - 测试并行化与状态隔离：在 `requirements-dev.txt` 引入 `pytest-xdist`，`scripts/validate_repository.py` 在检测到可用 `xdist` 时自动启用 `pytest -n auto --dist=loadscope`（保留无 `xdist` 环境串行回退与完整 `CHECKS` 门禁）；`tests/conftest.py` 新增 `autouse` `reset_cached_tempdir()` 避免 worker 内跨测试临时目录缓存串扰。
   - 工作流缓存与并发保护：为实际安装 `requirements-dev.txt` 的 3 个 Linux 作业（`repo-validation.yml/validate`、`skills-provenance-ci.yml`、`publish-release.yml`）启用 `actions/setup-python` `cache: 'pip'`（刻意排除仅装 `pytest` 的 `installer-portability` 以防竞争污染主缓存键）；7 个工作流补全非 PR `concurrency.group`（`publish-release.yml` 保持 `verified-release-${{ github.run_id }}` 与 `cancel-in-progress: false`）。
   - 热路径与视图生成器优化：`scripts/export_openclaw_skills.py` 改用集合查重与增量字节/权限同步；`scripts/validate_skill_sources.py`、`scripts/reconcile_artifact_inventory.py`、`scripts/check_skill_references.py` 与 `scripts/provenance_v2.py` 预构建索引与正则并补充畸形列表字段类型保护；视图生成器内容未变跳过重写并加入 symlink / 父目录 symlink 校验；`scripts/sync_upstream.py` 补全 `ModuleNotFoundError` 导入回退。
   - **Before / After 实测数据（`pytest --collect-only -q tests` 前后均为 3,836 用例，精确集合 `EXACT_EQUAL: True`）**：
     - **WSL2 本地 `validate_repository.py --refresh`**：`203.40s` → **`41.99s` – `48.59s`**（`pytest` `176.46s` → **`32.71s` – `35.46s`**；`refresh_repo_views.py` `11.80s` → `1.41s`；`validate_skill_sources.py` `4.75s` → `0.95s`；`reconcile_artifact_inventory.py` `3.32s` → `0.30s`）。
     - **GitHub Actions 远端实测**：
       - `Repository Validation` `validate` 作业：由基线（`0bf9446e`，run `45590201327`）**`6m02s`** 降至 `main` 合并提交 `f4515647`（run `46262001764`，`main` 首跑冷缓存）**`2m36s`**（**2.32× 提速**，其中 `Refresh and validate repository` 步骤 `5m17s` → **`1m51s`**，`pytest` `255.2s` → **`97.75s`**；PR #168 `ceb5cd05` 热缓存 run `46260122496` 实测 `2m21s`）。
       - `skills-provenance-ci`：由 `53s`（`45590201445`）降至 **`39s`**（`46262001665`，job `35s`，并已保存 `main` 主 pip 缓存键）。
       - `CodeQL`：由 `2m02s`（`45590201365`）降至 **`1m37s`**（`46262001820`，`Analyze (python)` `1m34s`），且 `refs/heads/main` 开放 Code Scanning 告警保持 **`0`**。
3. **双语 README 常青化对齐（PR #167，`0bf9446e` / `acec6a11`）**：
   - 将 `README.md` 与 `README.en.md` 精简整理为常青结构，对齐 `scripts/refresh_repo_views.py` 自动视图同步并补充 `tests/test_refresh_repo_views.py` 回归测试。

## 浏览器基础能力与全仓上游同步（`7/7 current` & 296 技能刷新）

- **浏览器基础能力升级（`check_browser_foundations.py` 复检 `7/7 current`、`Browser foundations: complete`）**：
  - `agent-browser`（`b68c23f5`）：升级至稳定版 **`v0.45.0`**（`f0a98351ec920bd826b22c98dacf8414f04b9832`，技能版本 `1.0.4`），同步 `upstream-core.md` 与 `commands.md`、`proxy-support.md`、`session-management.md`、`snapshot-refs.md`、`trust-boundaries.md`，补充 Firefox WebDriver BiDi 引擎及 `connect`/`--cdp` attach 模式、4 层 iframe 与选中 `frame` 作用域、`dialogOpened: true`、命令报错不可信页面数据边界及 `--allowed-domains`/`state` 更新；默认分支基线推进至 `3f43a2affd9944298104b7bb39d5f241aef85e91`。
  - `chrome-devtools-mcp`（稳定版保持 `1.14.0`）与 `modern-web-guidance-source`（分发稳定版保持 `1.0.2`）：完成发版后默认分支差异审阅并分别推进监控基线至 `597b029dc9f1c1bbb48b71dc3d8abf25efec6f8c` 与 `f5f5ea4e2fad1374b52fad2a70ef81ee0133b9c0`，未将未发布功能写入稳定版指引。
- **全仓上游同步与策展（Commit #2 `105e47a0` + 合入刷新 `734f05f4`）**：
  - `hermes-agent`（`NousResearch/hermes-agent`，MIT，`latest_release`/`replace`）：由 `v0.23.4` 升级至 **`v0.23.5`**（`a428f5344f777ccafe389c79d5b09384abef1437`，`path_commit: debab4af4e97c1aed124bc0725d84fad42a0bc0b`，技能版本 `2.0.28`），同步并发默认上限（3→10）、`terminal(persist_on_release=True)` 与 `desktop_project` 说明，并同步更新 `tests/test_official_hermes_artifact_set.py` 与 `in-house.skills.json` 中 `hermes-open-gsd-workflow` 的 `dependency_lock`（`d527159a...`）。
  - `llm-wiki`（`NousResearch/hermes-agent`，MIT，`monitor`）：保留本地 Astra 策展、`zh_description` 与只读查询边界，吸收 opt-in `typed-graph` 模式并新增与上游字节一致的 `references/typed-graph.md`（`8853f14616781729aa443b05cb7efcb6a7bca12c`），技能版本 `2.0.9`，检查点推进至 `38aee037f613836bcfbf51dcd597aac24eaa29d3`。
  - `azure-diagnostics`（`microsoft/azure-skills`，MIT，`fixed_ref`）：从 `0727d81638`（`1.2.10`）审阅升级至 **`7847020998043c6231929b364c35393b7cdab270`**（`1.2.16` / `v1.2.133`，技能版本 `1.0.1`），吸收 Flex Networking 指引与 `Microsoft.ResourceHealth/availabilityStatuses/current` REST 判读，新增 `references/functions/{durable,triggers}.md`，同步 `references/functions/README.md` 与 6 个脚本（保留 `aks-baseline.sh` `100755` 权限且全部 `bash -n` 通过）。
  - `improve-codebase-architecture`（`mattpocock/skills`，MIT，`fixed_ref`）：从 `49dd158d10` 审阅升级至 **`d1478fcb140db0b93c0c8df17bcfd311844749d0`**（`v1.3.2`，技能版本 `1.0.3`），在保留按需委派边界的同时吸收并行子代理 `fresh context window` 隔离说明。
  - `Jeffallan/claude-skills` 路径迁移（2 项）：`kubernetes-specialist` 与 `terraform-engineer` 迁移至 `plugin/skills/<name>/SKILL.md`（`path_commit: c9bb2629ec459c49b430308110e998b175781367`、`resolved_commit: 47f0a14aa42f379014a655b7e556d7fe36ed904c`），内容 0 差异且在线巡检恢复 `equal`。
  - **80+ 项零路径差异监控检查点推进（14 个上游仓库）**：涵盖 `Graphify-Labs/graphify`（`v0.9.123`，`5d962d2da8a9d8f50d632aaa8686d63dcf2450ff`）、`NousResearch/hermes-agent`（4 项 → `38aee037f6`）、`alirezarezvani/claude-skills`（8 项 → `d3cc4c6202`）、`Linked-API/linkedin-skills`（2 项 → `ada92eb958`）、`ayghri/i-have-adhd`（`bc3cc3caab`）、`cloudflare/skills`（`ff191de7d9`）、`larksuite/cli`（23 项 → `c5fbf1a52d`）、`microsoft/azure-skills`（`azure-kubernetes` → `7847020998`）、`neondatabase/agent-skills`（`d3601d9e1f`）、`prisma/skills`（2 项 → `b4bebffd0d`）、`shadcn-ui/ui`（`0e5b2e621a`）、`simota/agent-skills`（30 项 → `b17017cb8d`）、`wshobson/agents`（4 项 → `c96b5f6552`）、`xiaolai/nlpm`（`fc045ddff2`）；同步推进 `tests/test_larksuite_cli_artifacts.py` 与 `tests/test_simota_upstream_governance.py` 检查点并保留历史审计断言。全仓 201 项在线复检 `artifact_changed=0`（唯一 `monitor_review=1` 为 `nlpm-audit` 检查间隙上游合并的 `dc4066e687`，已核实仅修改 `auditor/logs/events.jsonl`，对技能文件 0 差异）。

## 审慎保留项与决策边界

- **`answer-me-with-html`（保持 `5d5b86ddbeea500b7fec6b3e80ad273ad875b005` 不变）**：经安全与许可审查存在两项硬性阻断而不升级至上游 `v0.6.4`（`4ad397361b`）：
  1. 上游 `scripts/am.mjs` 膨胀至 1,186,077 字节 / 15,765 行并包含 `node:child_process`（`AM_TTS_CMD` 外部命令执行与后台 `__update-check`）、出网 `fetch`、`Function(...)` 与 `innerHTML`，将直接回退 `v4.0.0` 安全加固并破坏 `tests/test_code_scanning_security_regressions.py` 与本地受限离线渲染器边界。
  2. 上游新增 `licenses/OFL-Bangers.txt`（`OFL-1.1`），但技能目录内未附带任何字体二进制，按 `scripts/audit_licenses.py` `scoped_font_license_error()` 规则会直接阻断许可校验。
- **`open-gsd-core` / `open-gsd-pi` 外部 bundle**：当前仍固定为本地已验证的 `open-gsd/gsd-core@v1.11.0` 与 `open-gsd/gsd-pi@v1.16.0`（上游/npm 已有 `v1.23.0`），留作后续专项升级与 SLSA 校验。
- **`openai/skills`（21 项）**：因上游 `LICENSE.txt` 在 Apache-2.0 末尾附加微软版权声明且上游仓库提示迁移至 `openai/plugins`，在自动 SPDX 校验中仍返回 `unavailable`，本版继续保留仓库内既审可用快照。

## 验证范围与已知边界

- **WSL2 与本地验证实测范围**：在 WSL2 Linux + Node `v22.21.0` 下完成 `check_browser_foundations.py`（`7/7 current`）、`validate_repository.py --refresh`（`296 skills / findings: 0`，`lint_skill_quality`: `299 PASS`，`audit_skill_portfolio`: `296 keep, avg 95.0`，`audit_licenses`: `0 MISSING / 0 DISALLOWED SPDX`，`check_source_coverage`: `296/296 100.00%`；`pytest` `3831 passed, 5 skipped, 5 warnings, 397 subtests passed`，其中 5 项跳过经 `-rs` 核实全部来自 `tests/test_original_rust_examples.py` 因环境未安装 `rustc`）、真实 PostgreSQL `tests/test_database_designer_rls.py`（`3 passed, 0 skipped`，含非表所有者 `app_user` 端到端租户隔离）、`provenance_pipeline.py --mode all`（exit `0`）、`generate_repo_health_report.py` + `evaluate_repo_health.py`（`6/6 PASS`）、`npm test`、65 项 Node 安全单测（`65/65 pass`）、`actions-speedup` 单元测试（`25/25 OK`）以及 `pytest --collect-only -q tests` 3,836 用例名精确集合比对（`EXACT_EQUAL: True`）。
- **验证边界**：上述本地与 CI 门禁验证不替代在线真实 LLM 模型端到端行为评测、Rust 编译器现场构建或飞书 / Azure / Xquik 实盘账号接口联调。
