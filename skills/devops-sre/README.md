# DevOps / SRE

> This file is generated from the skill tree. Update source skills and rerun `python3 scripts/generate_category_readmes.py`.

面向发布、CI/CD、可观测性、故障响应和环境治理的技能集合。

当前分类共 **21** 个技能。

## 推荐先看

- [incident-commander](./incident-commander/) - 用于事故响应中的分诊、角色分配、沟通协调、缓解跟踪和复盘。
- [observability-designer](./observability-designer/) - 设计日志、指标、链路追踪、告警和服务运行目标。
- [azure-diagnostics](./azure-diagnostics/) - 使用授权范围内的指标、日志和脚本定位 Azure AKS、虚拟机及应用故障。
- [cloudflare-troubleshooting](./cloudflare-troubleshooting/) - 依据实际配置排查 Cloudflare DNS、TLS 和重定向问题。

## 技能总览

| 技能 | 简介 | 目录 | 详情 |
|------|------|------|------|
| `azure-cloud-migrate` | 规划从其他云或本地迁移至 Azure 的评估、服务映射、切换和回退。 | [目录](./azure-cloud-migrate/) | [SKILL.md](./azure-cloud-migrate/SKILL.md) |
| `azure-cost` | 分析 Azure 账单变化，按资源、计量项、用量和单价核对成本差额。 | [目录](./azure-cost/) | [SKILL.md](./azure-cost/SKILL.md) |
| `azure-diagnostics` | 使用授权范围内的指标、日志和脚本定位 Azure AKS、虚拟机及应用故障。 | [目录](./azure-diagnostics/) | [SKILL.md](./azure-diagnostics/SKILL.md) |
| `azure-enterprise-infra-planner` | 规划 Azure 企业基础设施，包括登陆区、网络拓扑、身份、治理与灾备。 | [目录](./azure-enterprise-infra-planner/) | [SKILL.md](./azure-enterprise-infra-planner/SKILL.md) |
| `azure-kubernetes` | 用于规划和配置 Azure Kubernetes Service 集群，包括 SKU、网络、身份、部署就绪度和运维约束。 | [目录](./azure-kubernetes/) | [SKILL.md](./azure-kubernetes/SKILL.md) |
| `azure-messaging` | 排查 Azure Event Hubs 与 Service Bus 的连接、认证、消费和可靠性问题。 | [目录](./azure-messaging/) | [SKILL.md](./azure-messaging/SKILL.md) |
| `azure-prepare` | 为 azd 项目准备 azure.yaml、基础设施、环境配置和部署计划。 | [目录](./azure-prepare/) | [SKILL.md](./azure-prepare/SKILL.md) |
| `azure-storage` | 选型并排查 Azure Blob、Files、Queue、Table 和 Data Lake 存储。 | [目录](./azure-storage/) | [SKILL.md](./azure-storage/SKILL.md) |
| `azure-validate` | 部署前检查 Azure 项目配置、基础设施计划、权限和运行依赖。 | [目录](./azure-validate/) | [SKILL.md](./azure-validate/SKILL.md) |
| `beacon` | 为服务设计 SLO、错误预算、告警、链路追踪、仪表盘或容量规划时使用。 | [目录](./beacon/) | [SKILL.md](./beacon/SKILL.md) |
| `cc-devops-skills` | 提供基础设施、持续交付、容器和运行维护的实践指导。 | [目录](./cc-devops-skills/) | [SKILL.md](./cc-devops-skills/SKILL.md) |
| `cloudflare-troubleshooting` | 依据实际配置排查 Cloudflare DNS、TLS 和重定向问题。 | [目录](./cloudflare-troubleshooting/) | [SKILL.md](./cloudflare-troubleshooting/SKILL.md) |
| `env-secrets-manager` | 管理环境变量、密钥存储、泄露检测和凭据轮换。 | [目录](./env-secrets-manager/) | [SKILL.md](./env-secrets-manager/SKILL.md) |
| `gear` | 维护依赖、CI 工作流、容器构建、代码规范工具或排查构建失败时使用。 | [目录](./gear/) | [SKILL.md](./gear/SKILL.md) |
| `github-ops` | 通过 gh CLI 和 API 处理 GitHub 仓库、PR、Issue、Review、标签、发布和 Actions 协作。 | [目录](./github-ops/) | [SKILL.md](./github-ops/SKILL.md) |
| `golang-observability` | 为 Go 服务设计 slog、OpenTelemetry、Prometheus、持续剖析及可靠性告警。 | [目录](./golang-observability/) | [SKILL.md](./golang-observability/SKILL.md) |
| `incident-commander` | 用于事故响应中的分诊、角色分配、沟通协调、缓解跟踪和复盘。 | [目录](./incident-commander/) | [SKILL.md](./incident-commander/SKILL.md) |
| `observability-designer` | 设计日志、指标、链路追踪、告警和服务运行目标。 | [目录](./observability-designer/) | [SKILL.md](./observability-designer/SKILL.md) |
| `release-manager` | 组织版本、变更记录、发布制品和发布后验证。 | [目录](./release-manager/) | [SKILL.md](./release-manager/SKILL.md) |
| `senior-architect` | 分析系统架构、依赖、扩展性和关键技术取舍。 | [目录](./senior-architect/) | [SKILL.md](./senior-architect/SKILL.md) |
| `triage` | 处理线上事故时使用：定级、评估影响、协调止损与沟通，并推进根因分析和复盘。 | [目录](./triage/) | [SKILL.md](./triage/SKILL.md) |

## 维护方式

- 新增技能时保持 `skills/<category>/<skill-name>/SKILL.md` 结构。
- 若技能有 `scripts/`、`references/`、`assets/`，优先复用并保持说明同步。
- 修改分类内容后可重新运行：`python3 scripts/generate_category_readmes.py`
