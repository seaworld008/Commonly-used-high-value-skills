# 2026-12-13 全仓审查与技能选型

[逐项记录](./maintenance-audit-2026-12-13.json)覆盖 16 类、327 个规范技能。75 个入口更新了补丁版本，其中 63 个调整了英文或中文描述。4 个技能只同步许可通知，248 个保留原文件。保留全部名称和路径，49 个已退役名称没有重新收录。

## 常见需求怎么选

| 需求 | 首选入口 | 相邻场景 |
| --- | --- | --- |
| 构建或命令中断，判断能否重试 | `debugging-and-error-recovery` | 间歇性复现用 `diagnosing-bugs`，跨组件根因分析用 `systematic-debugging`，只调查缺陷影响用 `scout` |
| 审查本地改动 | `code-review-and-quality` | 托管 PR 审查用 `pr-review-expert`，准备审查交接用 `requesting-code-review` |
| 一次性网页操作 | `playwright` | 测试套件用 `playwright-pro`，实时网络或样式排查用 `browser-testing-with-devtools` |
| 有明确问题的简短调研 | `research` | 多来源报告用 `deep-research`，用户访谈用 `researcher`，将研究数据转为设计产物用 `ux-researcher-designer` |
| 准备 Azure 项目 | `azure-prepare` | 检查就绪状态用 `azure-validate`，已授权执行部署用 `azure-deploy` |
| 编辑飞书知识库页面内容 | `lark-doc` | 管理层级和成员用 `lark-wiki`，多维表格用 `lark-base`，电子表格用 `lark-sheets` |
| 规划 HyperFrames 分镜 | `hyperframes-creative` | 修改已有合成的动画时序用 `hyperframes-animation` |

只选对当前任务有帮助的入口。上表中的相邻技能无需按顺序加载。

### Selection guide for developers

Use `search` with a few task terms, then inspect the matching descriptions. For example, `Playwright CLI` finds an interactive browser workflow and `Playwright E2E` finds the suite workflow. `Azure preflight` identifies a readiness check. Select `azure-deploy` only for an authorized deployment. A host may honor the explicit invocation flag shown in the catalog. Search itself never invokes a skill.

## 策展决定

组合审计最初将 297 项列为保留、27 项列为改进、3 项列为替换或归档候选。后两组恰好覆盖上次精选的 30 个技能。逐项补充领域案例、判断依据与可观察结果，保留原来的质量分档。复查时 327 项均为保留，静态平均分从 91.4 变为 94.6。分数包含长度、结构和资源等因素，不能衡量模型效果。

三项归档候选都有其他入口没有覆盖的验收方法。为 `ios-design` 增加嵌套编辑、键盘与 VoiceOver 的[测试表](../skills/product-design/ios-design/references/edit-session.md)，为 `ui-taste` 增加[同条件画面对比](../skills/product-design/ui-taste/references/comparison.md)，为 `vercel-composition-patterns` 增加[受控组件契约](../skills/developer-engineering/vercel-composition-patterns/references/picker-contract.md)。飞书、调试和审查入口通过明确目标对象和产物分工，避免合并后失去不同的权限和操作边界。

模型适配集中处理无条件指定模型、混合供应商项目提前退出、重复审批、首次失败就中止整个计划、固定尝试次数触发架构结论等问题。保留明确授权、数据保护、证据要求和仓库门禁。新版本不会修改客户端模型设置。

## 来源与版本

在线检查 230 条外部记录。初检使用仓库的 GitHub 制品提供器按来源分组，并用远端树的 Git 对象标识复用通过大小和哈希校验的本地内容。比较上次和本次提交中受管路径、文件模式和对象标识，结合实际差异推进 156 个监控检查点。另有 97 项本地或组合技能，不进入上游替换队列。

- 198 条与审阅基线一致，包括更新后再次用独立命令复核的 11 条 Superpowers 记录。26 条按固定快照策略跳过，无来源不可用或回滚。
- 6 条保持监控，未推进其上游基线。`claude-api` 保留本地模型选择改进，跨语言示例需单独验证。`shadcn` 的新组件基座、`neon-postgres` 的新服务范围、`linkedin` 的联系人字段和 `x-twitter-scraper` 的外部支持流程需额外兼容或权限验证。`security-audit` 保留已审阅的方法和验证器，未替换大批规则文件。
- [Hermes v1.0.3](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.3) 同步稳定镜像和组合依赖锁。保留[完整凭据通知](https://github.com/NousResearch/hermes-agent/blob/v1.0.3/LICENSE)。只为逐字比对过的完整许可变体补充指纹，许可字节变化仍会触发复核。
- [Azure App Service 新入口](https://github.com/microsoft/azure-skills/blob/6ba8673946c3571c5b0dcf51fe0422cc26d2ada6/skills/azure-appservice-deploy/SKILL.md) 已兼容多语言。本地保留 Python 专项入口和原始出处，改为监控新路径。
- 验证了 [OpenCLI 2.1.0](https://github.com/jackwener/opencli/releases/tag/v2.1.0) 的单参数搜索、arXiv 适配器帮助和错误结果。arXiv Python 脚本对参数编码、响应大小、XML 与论文版本链接增加回归测试。

## 验证边界

[浏览器基础检查](./browser-foundation-maintenance.md)覆盖 7 项来源。两个 MCP 均通过本地独立 Chrome 配置和合成页面的快照、点击、状态检查。没有访问用户已登录页面。图表辅助脚本用替身验证失败退出码和 CRLF 输入。未对生产云账号、付费服务或全部客户端做集成验收。

[25 组中英文选型场景](../evals/cross-agent/skill-selection.json)的 `query` 用于测试目录排序。模型升级时另用 `prompt` 在相同宿主、权限、版本和工具下独立比较，记录实际选择、任务结果、无关追问和越界操作。`expected` 与 `avoid` 供复核使用，不随请求一起提供给被测模型。本次没有运行模型对照实验。
