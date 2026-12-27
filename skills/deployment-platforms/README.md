# 部署平台 / Deployment Platforms

> This file is generated from the skill tree. Update source skills and rerun `python3 scripts/generate_category_readmes.py`.

聚焦 Vercel、Netlify、Render、Cloudflare 等部署平台的发布与接入技能。

当前分类共 **11** 个技能。

## 推荐先看

- [cloudflare-deploy](./cloudflare-deploy/) - 用于将应用部署到 Cloudflare 并处理相关发布流程。
- [netlify-deploy](./netlify-deploy/) - 用于将网站或应用部署到 Netlify 并获取预览或生产链接。
- [render-deploy](./render-deploy/) - 用于将服务或应用部署到 Render 并处理运行配置。
- [vercel-deploy](./vercel-deploy/) - 用于将应用或网站部署到 Vercel，创建预览部署或生产发布链接。

## 技能总览

| 技能 | 简介 | 目录 | 详情 |
|------|------|------|------|
| `azure-deploy` | 使用已验证的 azd、Bicep 或 Terraform 工作流部署已准备好的 Azure 应用。 | [目录](./azure-deploy/) | [SKILL.md](./azure-deploy/SKILL.md) |
| `cloudflare-agents-sdk` | 使用 Cloudflare Agents SDK（`agents`、`AIChatAgent`）在 Workers 与 Durable Objects 上构建、调试及部署有状态 AI Agent、RPC、工作流与 MCP 服务。 | [目录](./cloudflare-agents-sdk/) | [SKILL.md](./cloudflare-agents-sdk/SKILL.md) |
| `cloudflare-deploy` | 用于将应用部署到 Cloudflare 并处理相关发布流程。 | [目录](./cloudflare-deploy/) | [SKILL.md](./cloudflare-deploy/SKILL.md) |
| `durable-objects` | 为 Cloudflare Durable Objects 设计状态分区、幂等写入、定时唤醒和连接恢复。 | [目录](./durable-objects/) | [SKILL.md](./durable-objects/SKILL.md) |
| `netlify-deploy` | 用于将网站或应用部署到 Netlify 并获取预览或生产链接。 | [目录](./netlify-deploy/) | [SKILL.md](./netlify-deploy/SKILL.md) |
| `pipe` | 持续集成工作流、触发策略、安全加固和复用设计。 | [目录](./pipe/) | [SKILL.md](./pipe/SKILL.md) |
| `python-appservice-deploy` | 将 Python 应用代码部署到 Azure App Service，并验证构建、启动和健康状态。 | [目录](./python-appservice-deploy/) | [SKILL.md](./python-appservice-deploy/SKILL.md) |
| `render-deploy` | 用于将服务或应用部署到 Render 并处理运行配置。 | [目录](./render-deploy/) | [SKILL.md](./render-deploy/SKILL.md) |
| `scaffold` | 搭建云基础设施或本地开发环境时使用：Terraform/OpenTofu、Docker Compose、密钥管理与成本门禁。 | [目录](./scaffold/) | [SKILL.md](./scaffold/SKILL.md) |
| `shard` | 多租户架构、租户隔离、路由和规模化设计。 | [目录](./shard/) | [SKILL.md](./shard/SKILL.md) |
| `vercel-deploy` | 用于将应用或网站部署到 Vercel，创建预览部署或生产发布链接。 | [目录](./vercel-deploy/) | [SKILL.md](./vercel-deploy/SKILL.md) |

## 维护方式

- 新增技能时保持 `skills/<category>/<skill-name>/SKILL.md` 结构。
- 若技能有 `scripts/`、`references/`、`assets/`，优先复用并保持说明同步。
- 修改分类内容后可重新运行：`python3 scripts/generate_category_readmes.py`
