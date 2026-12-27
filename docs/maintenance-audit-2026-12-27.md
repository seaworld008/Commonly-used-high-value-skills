# 2026-12-27 技能审查与选型

从 16 类、327 个技能开始，更新 23 个入口，保留另 304 个，新增 4 个。
[逐项审查记录](./maintenance-audit-2026-12-27.json)列出 331 个技能的静态分数、入口变更和来源决定。现有 49 个退役名称没有重新收录。
所有公开名称和路径均保留，安装器继续使用共享技能目录。

## 新增入口

2026-12-27 的三源发现共返回 4,104 条原始结果。筛选、排除已有和退役名称并去重后剩 3,110 个候选，三个来源均未报告查询错误。下表为本次 skills.sh 查询返回的安装计数，不能据此推断近期增量、独立用户或安全性。以可追溯的官方源码和本地能力缺口作为最终选择依据。[来源清单](./sources/december-picks-2026-12.skills.json)包含固定提交、路径、原文摘要和许可检查点。

| 目录条目 | 观察计数 | 适合交给它的任务 | 如何验证 |
| --- | ---: | --- | --- |
| [azure-cost](https://skills.sh/microsoft/azure-skills/azure-cost) | 362,649 | [分析账单](../skills/devops-sre/azure-cost/SKILL.md)，按相同周期、币种和成本口径核对差额 | Python Decimal 示例将 52 的增加拆成用量增加 80 和价格影响 −28 |
| [write-swift](https://skills.sh/emilkowalski/skills/write-swift) | 239,029 | [定位 Swift 并发问题](../skills/developer-engineering/write-swift/SKILL.md)，检查 actor 在挂起后的状态 | Swift 6 严格并发模式编译并运行，旧结果无法覆盖新请求 |
| [durable-objects](https://skills.sh/cloudflare/skills/durable-objects) | 167,537 | [设计有状态 Workers](../skills/deployment-platforms/durable-objects/SKILL.md)，检查预订、重试和定时任务 | SQLite 内存库允许不同用户复用编号，拒绝同一用户的重复回执 |
| [firebase-firestore](https://skills.sh/firebase/agent-skills/firebase-firestore) | 163,515 | [排查 Firestore 查询](../skills/developer-engineering/firebase-firestore/SKILL.md)，定位同时间戳下翻页遗漏 | Python 固定数据复现单字段游标漏行，复合排序后四条记录完整 |

Microsoft 已拆分原目录。这里的 `azure-cost` 采用 [成本分析入口](https://github.com/microsoft/azure-skills/blob/c41c3addb1be8594bdc092ec192dfbafcfa67994/.github/plugins/azure-cost/skills/cost-analysis/SKILL.md)，专注既有账单。四个入口均经本地改写，保留上游许可证，不自动安装依赖或发布云配置。

### Search by task

Use `Swift 并发` for stale completion handling, `Azure 账单` for cost reconciliation,
`Durable Objects alarms` for delivery retries and `Firestore 游标` for tied page boundaries.
The [30 selection cases](../evals/cross-agent/skill-selection.json) test catalog ranking.
They do not measure model selection accuracy.

## 合并与淘汰

- 将 [improve-animations](https://skills.sh/emilkowalski/skills/improve-animations) 的审查、反向中断和帧耗时判断合入 [review-animations](../skills/product-design/review-animations/SKILL.md)。原作者已更换文件结构，这里保留可直接调用的名称，移除重复检查和缺失链接。
- [setup-pre-commit 上游退役说明](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/.changeset/remove-setup-pre-commit.md)指出，原流程可能将无关修改一并提交。本地版有独立的部分暂存与失败恢复验收，明确禁止全量暂存。保留最后核实的许可来源。Gear 的两个参考文件已从上游移除，仍被本地入口引用，同样固定在可验证的版本。
- 淘汰 arXiv 入口中重复的 XML 解析片段，统一由有大小限制和 DTD 检查的脚本处理。新增 `--metadata` 输出，能检测请求的论文版本缺失。
- 周报从 GitHub 默认分支解析不可变提交，再枚举树。拒绝截断结果。skills.sh 条目若缺少可匹配的仓库、名称与路径，不进入推荐。安装数只用于排序，发布者仍需独立核对。

## 来源与兼容性

首先完成[浏览器基础检查](./browser-foundation-maintenance.md)，适配 4 个稳定版本和 Google 作者库变化，7 项在线复查通过。OpenCLI 2.2.0 验证了命令帮助、arXiv 适配器搜索和参数说明。Hermes v1.1.1 复核桌面连接指引和依赖锁。飞书消息搜索补充了分页中断和续读标记。

常规串行检查较慢，改用仓库同一 GitHub 制品提供器按仓库并行检查。受管文件先核对 SHA-256，再按 Git blob 标识复用相同字节。对比审阅点到远端的声明路径、模式与对象，区分目录外更新、内容变动和不可用来源。

| 原 230 条外部来源 | 数量 |
| --- | ---: |
| 在线比较一致 | 59 |
| 完成差异审阅并记录监控检查点，含迁移后的动效审查 | 108 |
| 升级稳定版镜像或本地适配并复核 | 2 |
| 上游移除文件，复核后固定保留 | 2 |
| 有差异，保留原审阅点 | 33 |
| 按既有快照策略跳过 | 26 |

另有 97 个本地或组合技能以及本次新增的 4 个固定来源。三项初检缺失均已处理并重查。检查时间和同步版本分别记录。33 条待审项目中，27 条来自 Simota，涉及角色协作规范和成套参考资料。其余为 `claude-api`、`security-audit`、`shadcn`、`linkedin`、`neon-postgres` 和 `x-twitter-scraper`。多语言接口、检查规则、服务范围及外部账号操作需要独立验证，不直接覆盖本地实现。逐项记录中 `review_pending` 保留观察到的提交与变化路径数。

## 验证边界

组合审计平均 94.6 分，331 个入口均为保留。分数反映结构、资源和选型提示，不代表模型表现。单独测试了浏览器合成页面、临时 PostgreSQL 数据库、安装器及上述离线示例。未测试付费云环境、用户登录会话或不同模型的实际触发率。发布证据以各 PR 和合并提交上的检查、GitHub Release 清单与 SHA-256 校验文件为准。
