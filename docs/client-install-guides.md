# 客户端安装指南

## 按任务查找技能

```bash
npx github:seaworld008/Commonly-used-high-value-skills search "Playwright E2E"
npx github:seaworld008/Commonly-used-high-value-skills search 飞书审批 --category knowledge-and-pm-integrations --json
```

搜索使用发行包内置目录，无需读取已安装的技能、账号或个人配置。首次通过 npx 获取发行包需要联网。在检出目录直接运行 `node bin/install-skills.js search 动态字体` 可以离线查询。搜索结果包含目录、名称和用途，`explicit_invocation` 表示技能声明了显式调用限制，具体行为取决于宿主。用 `--skill` 选择所需名称，搭配 `--dry-run` 检查安装计划。

## 共享安装

默认命令将本仓库发行包中 `skills/<分类>/<技能>` 平铺到用户共享目录 `~/.agents/skills`。安装器自动发现已有的客户端目录，并按技能建立目录链接。在 Windows 上使用目录联接。

```bash
npx github:seaworld008/Commonly-used-high-value-skills install --dry-run
npx github:seaworld008/Commonly-used-high-value-skills install
```

在仓库检出中可运行 `node bin/install-skills.js install`。在日常升级时使用相同的安装命令，并固定到所需的 GitHub Release 标签。编辑技能时直接修改共享目录里的那一份。

| 客户端 | 用户级发现或链接位置 |
| --- | --- |
| Codex | 直接读取 `~/.agents/skills`。迁移时清理可验证的旧 `~/.codex/skills` 同名副本。 |
| Claude Code | `~/.claude/skills/<技能>` 链接到共享目录。 |
| Cursor | `~/.cursor/skills/<技能>` 链接到共享目录。 |
| Antigravity | 使用已存在的 `~/.gemini/config/skills`，或通过原有 `~/.gemini/antigravity/skills` 接入。 |
| OpenClaw | 直接发现 `~/.agents/skills`，安装器也为已有的 `~/.openclaw/skills` 建立兼容链接。 |

### 选择技能和客户端

```bash
npx github:seaworld008/Commonly-used-high-value-skills install --target codex,claude --skill docx,pdf
npx github:seaworld008/Commonly-used-high-value-skills install --target openclaw
npx github:seaworld008/Commonly-used-high-value-skills install --all
```

`--all` 显式连接所有支持的用户目标，包括未自动发现的客户端。用 `--category` 和 `--skill` 限定同步范围。自定义共享目录可传 `--shared-root <目录>`，此时 Codex 通过其客户端目录的链接读取。单个 OpenClaw 目标可用 `--dir` 指定链接目录。

### 旧安装和本地定制

- 安装器只用一份共享技能。旧副本在确认内容可由共享目录提供后才换成链接，Codex 的可验证旧副本直接移除。
- 保留同名技能的单一已管理本地定制。多个不同定制同时存在时，保持原路径并显示 `Preserved conflict`；旧的独立安装、外部链接和客户端无关文件继续保留。
- 共享目录内的 `.high-value-skills-manifest.json` 记录发行基线。共享模式下的 `--prune-retired` 只清理未改动的已管理退役技能及已验证链接。
- 在客户端通过技能菜单核对入口。出现错误时重跑 `--dry-run` 检查实际路径和冲突，解决后重试。
- 安装器记录共享锁持有者的 PID。异常中断后，若确认 `.high-value-skills-shared-lock/owner.json` 中的进程已退出，可移除该锁文件和空锁目录后重试。迁移过程中发现的共享目录变更归档到单独的备份目录。

### 项目隔离和独立目录

```bash
npx github:seaworld008/Commonly-used-high-value-skills install --target agents-project
npx github:seaworld008/Commonly-used-high-value-skills install --target claude-project
npx github:seaworld008/Commonly-used-high-value-skills install --target custom --dir ./vendor/agent-skills
```

项目或独立目标维护各自的单一副本。正式的用户级跨客户端安装使用共享模式。

## Hermes Agent 和受管可选包

Hermes Agent 可直接浏览仓库的 `skills/`，也可根据宿主支持的目录设置使用共享内容。适用的组合工作流见 [Hermes Open GSD Workflow](../skills/ai-agent-platform/hermes-open-gsd-workflow/SKILL.md)。

Open GSD Core 保持显式安装，由独立的上游安装器管理：

```bash
npx github:seaworld008/Commonly-used-high-value-skills list-bundles
npx github:seaworld008/Commonly-used-high-value-skills install --bundle gsd-core --target codex --dry-run
```

<a id="openclaw"></a>
## OpenClaw

共享安装使用兼容的平铺布局。对于客户端识别和依赖状态，运行：

```bash
openclaw skills list
openclaw skills check
```

旧版仓库的 `openclaw-skills/` 不再随 Git 或发布包分发。如果配置曾指向该路径，使用上面的 OpenClaw 安装命令迁移。需要在仓库内预览平铺结构时，可以运行 `python3 scripts/export_openclaw_skills.py` 创建本地链接视图。该视图不进入 Git。

## 维护

维护人员编辑 `skills/<分类>/<技能>`，运行 `python scripts/validate_repository.py --refresh` 重新生成目录和运行校验。用户级安装与仓库生成是两个操作，仓库校验不会写入用户客户端目录。
