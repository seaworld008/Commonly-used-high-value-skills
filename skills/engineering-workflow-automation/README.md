# 工程工作流自动化 / Workflow Automation

> This file is generated from the skill tree. Update source skills and rerun `python3 scripts/generate_category_readmes.py`.

聚焦 GitHub、浏览器自动化、CI 排障、Playwright 与工程协作自动化。

当前分类共 **15** 个技能。

## 推荐先看

- [jupyter-notebook](./jupyter-notebook/) - 创建和维护用于分析、实验及教学的 Jupyter 笔记本。
- [playwright](./playwright/) - 需要在终端用 playwright-cli 自动化真实浏览器时使用：页面导航、表单填写、快照截图、数据提取和界面流程调试。
- [actions-speedup](./actions-speedup/) - 诊断 GitHub Actions CI 耗时瓶颈，基于运行日志与代码层分析在不减测的前提下实施并验证提速。
- [gh-address-comments](./gh-address-comments/) - 用于通过 gh CLI 处理当前分支的 GitHub PR Review 评论或 Issue 评论。

## 技能总览

| 技能 | 简介 | 目录 | 详情 |
|------|------|------|------|
| `actions-speedup` | 诊断 GitHub Actions CI 耗时瓶颈，基于运行日志与代码层分析在不减测的前提下实施并验证提速。 | [目录](./actions-speedup/) | [SKILL.md](./actions-speedup/SKILL.md) |
| `agent-browser` | 使用 agent-browser 的任务会话、可访问性快照和元素引用完成网页自动化，并按已安装版本加载操作指引。 | [目录](./agent-browser/) | [SKILL.md](./agent-browser/SKILL.md) |
| `billing-automation` | 用于构建订阅计费、自动开票、续费生命周期和催收管理流程。 | [目录](./billing-automation/) | [SKILL.md](./billing-automation/SKILL.md) |
| `gh-address-comments` | 用于通过 gh CLI 处理当前分支的 GitHub PR Review 评论或 Issue 评论。 | [目录](./gh-address-comments/) | [SKILL.md](./gh-address-comments/SKILL.md) |
| `gh-fix-ci` | 读取 GitHub Actions 失败日志，修复 CI 并验证 PR 检查。 | [目录](./gh-fix-ci/) | [SKILL.md](./gh-fix-ci/SKILL.md) |
| `guardian` | 整理提交或评审合并请求时使用：变更分类、PR 质量与风险评分、分支策略和合并把关。 | [目录](./guardian/) | [SKILL.md](./guardian/SKILL.md) |
| `harvest` | 采集合并请求信息并生成工作报告和发布材料。 | [目录](./harvest/) | [SKILL.md](./harvest/SKILL.md) |
| `jupyter-notebook` | 创建和维护用于分析、实验及教学的 Jupyter 笔记本。 | [目录](./jupyter-notebook/) | [SKILL.md](./jupyter-notebook/SKILL.md) |
| `latch` | 配置和维护生命周期钩子、质量门禁和自动化守卫。 | [目录](./latch/) | [SKILL.md](./latch/SKILL.md) |
| `opencli-usage` | 使用 OpenCLI 查找网站适配器、核对命令参数，并从公开页面或已授权的 Chrome 会话获取结构化结果。 | [目录](./opencli-usage/) | [SKILL.md](./opencli-usage/SKILL.md) |
| `playwright` | 需要在终端用 playwright-cli 自动化真实浏览器时使用：页面导航、表单填写、快照截图、数据提取和界面流程调试。 | [目录](./playwright/) | [SKILL.md](./playwright/SKILL.md) |
| `playwright-pro` | 用于高级 Playwright 测试、诊断、稳定性和浏览器自动化。 | [目录](./playwright-pro/) | [SKILL.md](./playwright-pro/SKILL.md) |
| `setup-pre-commit` | 为 JavaScript 或 TypeScript 仓库配置 Husky 和 lint-staged 提交前检查。 | [目录](./setup-pre-commit/) | [SKILL.md](./setup-pre-commit/SKILL.md) |
| `web-scraper` | 用于网页抓取、结构化数据提取、爬取策略、选择器设计和增量更新。 | [目录](./web-scraper/) | [SKILL.md](./web-scraper/SKILL.md) |
| `yeet` | 按用户要求暂存、提交、推送改动并创建 GitHub PR。 | [目录](./yeet/) | [SKILL.md](./yeet/SKILL.md) |

## 维护方式

- 新增技能时保持 `skills/<category>/<skill-name>/SKILL.md` 结构。
- 若技能有 `scripts/`、`references/`、`assets/`，优先复用并保持说明同步。
- 修改分类内容后可重新运行：`python3 scripts/generate_category_readmes.py`
