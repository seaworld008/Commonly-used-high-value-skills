# Issue #151 技能精选

本批按用户给出的候选名单收录 30 个技能，规范技能由 297 个增至 327 个，仍分布在现有 16 个分类。候选榜单的安装量仅作为发现线索。

## 收录依据

- 对 27 个外部改编逐项核对 Git 提交、源文件 blob 和完整许可证。使用原始许可证副本及来源 v2 清单。Azure 与 HyperFrames 核对的是稳定版，其余外部来源按提交固定证据并继续监控。
- `ui-taste` 和 `ios-design` 由 Uizze 官网分发。本仓为这两个入口编写了独立 UI 审查与 iOS 指南，依据公开标准和苹果设计文档。 `vercel-composition-patterns` 使用 React 官方文档编写本地版，因为本次未在 Vercel 候选的固定来源核验到完整的许可文本。Vercel 的网页审查技能使用独立指南库的 MIT 证据。
- HyperFrames 采用整合后的上游运动设计与分镜文档，保留两个受请求的入口，并在文件中标注本地改编。Prisma 的旧数据库设置名称仅在显式调用时触发，随后转到与项目版本匹配的设置流程。 `setup-ts-deep-modules` 也按显式调用处理。
- Reddit 工作流交付带关联披露的回复草稿，由人工审核。飞书、Sleek、Azure 和 Prisma 涉及真实账户及外部写入的动作在各自指南中说明前提。

## 候选清单

| 技能 | 收录形式 | 来源 |
| --- | --- | --- |
| [`azure-ai`](../skills/ai-agent-platform/azure-ai/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-ai/SKILL.md) |
| [`azure-aigateway`](../skills/ai-agent-platform/azure-aigateway/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-aigateway/SKILL.md) |
| [`azure-cloud-migrate`](../skills/devops-sre/azure-cloud-migrate/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-cloud-migrate/SKILL.md) |
| [`azure-compliance`](../skills/security-and-reliability/azure-compliance/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-compliance/SKILL.md) |
| [`azure-deploy`](../skills/deployment-platforms/azure-deploy/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-deploy/SKILL.md) |
| [`azure-enterprise-infra-planner`](../skills/devops-sre/azure-enterprise-infra-planner/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-enterprise-infra-planner/SKILL.md) |
| [`azure-kusto`](../skills/developer-engineering/azure-kusto/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-kusto/SKILL.md) |
| [`azure-messaging`](../skills/devops-sre/azure-messaging/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-messaging/SKILL.md) |
| [`azure-prepare`](../skills/devops-sre/azure-prepare/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-prepare/SKILL.md) |
| [`azure-storage`](../skills/devops-sre/azure-storage/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-storage/SKILL.md) |
| [`azure-validate`](../skills/devops-sre/azure-validate/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-validate/SKILL.md) |
| [`design-mobile-apps`](../skills/product-design/design-mobile-apps/SKILL.md) | MIT 策展 | [依据](https://github.com/designed-by-ai/skills/blob/f47b51b1bccec1eb6394709edd0230db0c32863f/skills/design-mobile-apps/SKILL.md) |
| [`diagnosing-bugs`](../skills/ai-workflow/diagnosing-bugs/SKILL.md) | MIT 策展 | [依据](https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/engineering/diagnosing-bugs/SKILL.md) |
| [`entra-app-registration`](../skills/security-and-reliability/entra-app-registration/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/entra-app-registration/SKILL.md) |
| [`hyperframes-animation`](../skills/multimodal-media/hyperframes-animation/SKILL.md) | Apache-2.0 策展 | [依据](https://github.com/heygen-com/hyperframes/blob/06dfdbda34a8132b4062b17ec05f5689b6abd5b4/skills/hyperframes/references/motion.md) |
| [`hyperframes-creative`](../skills/multimodal-media/hyperframes-creative/SKILL.md) | Apache-2.0 策展 | [依据](https://github.com/heygen-com/hyperframes/blob/06dfdbda34a8132b4062b17ec05f5689b6abd5b4/skills/hyperframes/references/storyboard-format.md) |
| [`ios-design`](../skills/product-design/ios-design/SKILL.md) | 原创整理 | [依据](https://uizze.sh/.well-known/agent-skills/index.json) |
| [`lark-apps`](../skills/knowledge-and-pm-integrations/lark-apps/SKILL.md) | MIT 策展 | [依据](https://github.com/larksuite/cli/blob/71f8b946f483575999994023b31453eddf8110e8/skills/lark-apps/SKILL.md) |
| [`migrate-to-shoehorn`](../skills/developer-engineering/migrate-to-shoehorn/SKILL.md) | MIT 策展 | [依据](https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/misc/migrate-to-shoehorn/SKILL.md) |
| [`prisma-database-setup`](../skills/developer-engineering/prisma-database-setup/SKILL.md) | MIT 策展 | [依据](https://github.com/prisma/skills/blob/8bc720f16102b3acce16e789c027f19b26492e87/prisma-database-setup/SKILL.md) |
| [`prisma-driver-adapter-implementation`](../skills/developer-engineering/prisma-driver-adapter-implementation/SKILL.md) | MIT 策展 | [依据](https://github.com/prisma/skills/blob/8bc720f16102b3acce16e789c027f19b26492e87/prisma-driver-adapter-implementation/SKILL.md) |
| [`prisma-postgres-setup`](../skills/developer-engineering/prisma-postgres-setup/SKILL.md) | MIT 策展 | [依据](https://github.com/prisma/skills/blob/8bc720f16102b3acce16e789c027f19b26492e87/prisma-postgres-setup/SKILL.md) |
| [`python-appservice-deploy`](../skills/deployment-platforms/python-appservice-deploy/SKILL.md) | MIT 策展 | [依据](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/python-appservice-deploy/SKILL.md) |
| [`reddit-automation`](../skills/growth-operations-xiaohongshu/reddit-automation/SKILL.md) | MIT 策展 | [依据](https://github.com/flowkit-labs/skills/blob/90c852bee7aaf90a914b0ac066264a12690ed8ac/reddit-automation/SKILL.md) |
| [`research`](../skills/task-understanding-decomposition/research/SKILL.md) | MIT 策展 | [依据](https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/engineering/research/SKILL.md) |
| [`setup-pre-commit`](../skills/engineering-workflow-automation/setup-pre-commit/SKILL.md) | MIT 策展 | [依据](https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/misc/setup-pre-commit/SKILL.md) |
| [`setup-ts-deep-modules`](../skills/developer-engineering/setup-ts-deep-modules/SKILL.md) | MIT 策展 | [依据](https://github.com/mattpocock/skills/blob/9169c92c5e536f285f006f878095963b4afc675e/skills/in-progress/setup-ts-deep-modules/SKILL.md) |
| [`ui-taste`](../skills/product-design/ui-taste/SKILL.md) | 原创整理 | [依据](https://www.w3.org/TR/WCAG22/) |
| [`vercel-composition-patterns`](../skills/developer-engineering/vercel-composition-patterns/SKILL.md) | 原创整理 | [依据](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns) |
| [`web-design-guidelines`](../skills/product-design/web-design-guidelines/SKILL.md) | MIT 策展 | [依据](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md) |

## 验证范围

逐项检查触发描述、主流程、示例、验收步骤、许可证和来源。仓库流水线同时检查目录、OpenClaw 导出、历史组合依赖、包装和测试。
本地验证通过 3,835 项测试及 397 个子测试，本机缺少 PostgreSQL 环境，跳过 1 项集成测试。浏览器基础在线检查 7 项通过，安装器、65 项 Node 安全审计单测均通过。
在临时目录中向普通技能目录和 OpenClaw 分别安装了全部 30 项，并逐文件比对。HyperFrames v0.10.23 的示例项目 lint 为零错误和零警告，飞书 CLI v1.0.100 的 `apps` 与 `+get` 帮助可用。
验证范围覆盖仓库、安装和上述 CLI 行为。真实云资源、飞书组织、Reddit 登录账号、付费设计服务和模型行为需在各自环境另行验收。

[候选来源 Issue #151](https://github.com/seaworld008/Commonly-used-high-value-skills/issues/151)
