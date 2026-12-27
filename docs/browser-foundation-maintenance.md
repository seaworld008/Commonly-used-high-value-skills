# 浏览器基础能力的持续维护

浏览器软件版本、仓库技能版本、上游文档和正在运行的工具接口分别记录。
更新一个技能的日期，不能证明 CLI、MCP 或宿主插件已更新。

## 每次全仓更新的入口

```bash
python scripts/check_browser_foundations.py
python scripts/sync_all_upstream_skills.py
```

全仓入口已经内置第一步；独立命令适合只检查基础能力。定时 upstream-sync
也在发现新技能和全量检查之前运行它，并将结果写入同一周报和持续跟踪 issue。
不另外创建定时任务。网络失败保持失败，不得用上一次报告声称本次检查成功。

`docs/sources/browser-foundations.json` 是优先级和审阅基线：

- Google Modern Web Guidance：同时监控分发库及 modern-web-guidance-src 中的技能、指南、CLI/特性和许可文件，并比较 npm 版本及分发库稳定发布。指南正文适用单独的 CC-BY-4.0 授权，不能仅凭根 Apache-2.0 许可复制整个语料。

- agent-browser、Chrome DevTools MCP、Playwright MCP：同时查询 npm latest、
  GitHub 最新稳定发布以及默认分支中相关命令/技能文件的树摘要。
- DevTools 与 Playwright 的仓库技能来源：检查相关目录，而非只看整个仓库 HEAD。
- 通用同步器先检查 agent-browser、DevTools、Playwright，其他技能保持原顺序。
- 官方 Browser/Chrome/computer-use/node_repl 由宿主分发，仓库不复制内部源码；
  手动维护时读取当前宿主工具文档并检查应用更新渠道、实际加载的构建和接口。

树摘要包含路径、blob SHA 和文件 mode，能发现引用/模板/接口新增、修改及删除。
无关目录变化不会触发适配。路径消失、树被截断或 API/注册表失败均不能算“最新”。
已有 provenance 固定快照继续保留许可证及不可变来源；它不再掩盖后续稳定版发布。

## 状态与闭环

| 状态 | 含义 | 后续动作 |
| --- | --- | --- |
| current | 本次在线比较与已审阅的接口及稳定版一致 | 保留当前基线 |
| review_required | 新稳定版、包版本或接口摘要变化 | 审阅差异，适配技能和辅助文件 |
| unavailable | 任一必要来源未完成检查 | 记录失败来源，恢复后重试 |

报告整体对应 complete、degraded、failed。检查不会安装本机软件、替换技能，
也不会推进 `reviewed_*`。批量 apply 对后两种状态停止；只读全仓检查可继续
收集其他来源结果，但最终退出状态保留基础检查失败或待审阅事实。

适配步骤：

1. 从记录的 `reviewed_commit` 到报告的当前提交查看相关目录差异，核对发布说明、
   npm engines、实际安装包和 MCP tool schema。默认分支新增能力可能尚未发布，
   不把未发布参数写成稳定版已支持。
2. 更新触发描述、具体命令、session/ref 生命周期和引用/模板；保留本地兼容适配。
   按已安装版本动态加载指引，离线引用标注审阅版本，避免常用入口复制整套手册。
3. 更新 provenance v2 的精确引用、许可证检查点、artifact inventory 和摘要。
   不用刷新摘要冒充内容审阅，也不把本地改写声称为上游原文。
4. 运行相关回归测试和 `python scripts/validate_repository.py --refresh`。
   CLI help、MCP initialize/tools/list 和真实页面交互分别记录，不能互相替代。
5. 审查后手工更新 policy 的 `reviewed_commit`、`reviewed_tree_digest`、
   `reviewed_version`、`reviewed_release` 和 `reviewed_at`，提交技能与基线的同一批变更。
   重新在线检查，只有全部目标完成才是 complete。

持续演进并非无条件追随默认分支或自动覆盖全部文本；它要求新变化可靠地进入
待审阅队列、适配有验证、基线有证据。新增基础后端时，将它的来源和验收契约
加入同一 policy 与测试，避免分散维护多个互不关联的版本清单。

## 本次审阅（2026-11-18）

- agent-browser 稳定版 0.43.0：更新 core/reference/template 快照；入口采用任务
  session、按 `--ref` 加载资料、snapshot 优先和条件等待；Node 最低 22。
- Chrome DevTools MCP 1.13.0：pageId 默认路由、logpoints、按页面网络 mock、
  JavaScript 禁用与实验性工具组边界；以当前服务端 schema 为准。
- Playwright MCP 0.0.85：区分 MCP、CLI 与宿主原生 browser 的版本及 refs。
- 发布后的默认分支命令变化仅作为后续监控基线；稳定版指引仍按上述发布范围。
- 宿主 browser 更新后重新读取其实际 API；仓库没有一个应替代宿主指令的
  同名通用 browser 快照，不新增职责重复的 wrapper。

## 本次审阅（2026-11-23）

- Playwright MCP 稳定版升至 0.0.86（要求 Node.js >= 20）：更新 `playwright` 技能，补充
  `--session-name` / `--session-color` 扩展标签组会话、`browser_close` 全浏览器关闭与
  `browser_tabs` 单标签关闭区分、防重名下载保留以及 Linux ARM64 Chrome 安装。
- agent-browser（稳定版保持 0.43.0）、Chrome DevTools MCP（稳定版保持 1.13.0）与
  `modern-web-guidance-src`（分发稳定版保持 1.0.1）：完成默认分支路径差异审阅并推进
  监控基线，未将未发布默认分支变更写入稳定版指引。

## 本次审阅（2026-11-25）

- agent-browser 稳定版升至 0.44.0（`v0.44.0`，`0a923358ea989d7602f0d06507ad3447c62ffe9b`）：同步 `upstream-core.md` 与 `commands.md` / `session-management.md` / `snapshot-refs.md` / `streaming.md` / `trust-boundaries.md`，补充文档替换后旧 ref 报错 `"no longer loaded"`、WebMCP `[origin]` / `cross-origin` 与内联 JSON 调用、`--allowed-domains` 空列表拒绝、`tab keep` 及 `vercel` 技能改名。
- Chrome DevTools MCP 稳定版升至 1.14.0（`chrome-devtools-mcp-v1.14.0`）：更新 `browser-testing-with-devtools` 与 `browser-backends.md`，补充 `--backgroundNewPages`、`serviceWorkerId`（`sw-N`）网络与控制台检索、`get_css_styles` 计算样式与 CSS 变量内联解析、透明截图、网络 mock 的 abort/allow-origin 支持及工具执行期页面报错回传。
- `modern-web-guidance` 分发稳定版升至 1.0.2（`v1.0.2`，`2b4aa13a72dd47cd135b06ce5abfccd92e19b24f`）及 `modern-web-guidance-src`（`92686ac7d6ebd6c794b575335a7ff4a3e7f66ecb`）：更新 `SKILL.md` 与 `references/maintenance.md` 至 1.0.2，纳入 `js` 学科级指南提示及 `context-menu`/`teaser` 等新指南说明，并推进监控基线。

## 本次审阅（2026-11-29）

- agent-browser 稳定版升至 0.45.0（`v0.45.0`，`f0a98351ec920bd826b22c98dacf8414f04b9832`）：同步 `upstream-core.md` 与 `commands.md` / `proxy-support.md` / `session-management.md` / `snapshot-refs.md` / `trust-boundaries.md`，更新 `SKILL.md` 补充 Firefox WebDriver BiDi 引擎（`--engine firefox`）及 `connect`/`--cdp` attach 模式与限制、嵌套 iframe 4 层展开及选中 `frame` 内 `eval`/`console`/`errors` 作用域、`dialogOpened: true`、命令报错不可信页面数据边界、`--allowed-domains` Firefox 行为与 `state` 命令更新；同时完成发版后默认分支（`3f43a2affd9944298104b7bb39d5f241aef85e91`）差异审阅并推进监控基线，未将未发布默认分支变更写入稳定版指引。
- Chrome DevTools MCP（稳定版保持 1.14.0，`chrome-devtools-mcp-v1.14.0`）与 `modern-web-guidance-src`（分发稳定版保持 1.0.2，`v1.0.2`）：完成默认分支路径差异审阅（分别推进监控基线至 `597b029dc9f1c1bbb48b71dc3d8abf25efec6f8c` 与 `f5f5ea4e2fad1374b52fad2a70ef81ee0133b9c0`），确认许可边界无变化且未将未发布参数/规则写入稳定版指引。

## 本次审阅（2026-12-08）

- Chrome DevTools MCP 升至 1.15.0。核对了 `--idleTimeout` 的退出与断开行为、
  独立 CLI 的 `--sessionId` 和扩展服务工作线程路由。实际 npm 发布包通过
  MCP 初始化与 38 个工具的列表检查。
- Modern Web Guidance 升至 1.0.4。纳入分类检索的回退路径和新版指南索引。
  从实际 npm 发布包验证了版本、分类、搜索和按返回 ID 检索。
- agent-browser 0.45.0 和 Playwright MCP 0.0.86 的稳定版保持不变。已审阅
  agent-browser 的默认分支新增命令及 Playwright README 文字调整，保留
  稳定版命令范围。Playwright 技能目录摘要无变化。
- DevTools 技能来源与 Google 指南作者库的新差异已审阅，许可证范围保持原样。
  更新后在线检查为 7 项全部通过，验证覆盖版本与接口，未使用已登录浏览器。

## 本次审阅（2026-12-13）

- [Chrome DevTools MCP 1.16.0](https://github.com/ChromeDevTools/chrome-devtools-mcp/releases/tag/chrome-devtools-mcp-v1.16.0) 的默认工具清单有 37 项。核对了评论工具、作用于元素的快照和 CLI 等待时间。在隔离 Chrome 页面用 `#form` 取得局部快照，确认排除了相邻内容，按 UID 点击并重新验证按钮状态。
- [Playwright MCP 0.0.87](https://github.com/microsoft/playwright-mcp/releases/tag/v0.0.87) 的默认工具清单有 25 项。核对了扩展会话、显式共享、网络能力和快照版本。合成页的搜索返回父节点和按钮，点击父节点后界面状态未变，按角色及名称选择按钮后快照由 r1 更新为 r2。MCP 初始化返回的引擎标识与 npm 包版本分开记录。
- agent-browser 0.45.0 保持稳定版。默认分支中的观察参数、差异快照和后端变化继续监控。Google Modern Web Guidance 分发版为 1.0.4，作者库更新了表单评分控件、非矩形样式与评测工具。本地未复制指南语料。
- 重新运行在线检查，7 项均与审阅基线一致。实测使用本地合成数据，未替换个人浏览器配置或宿主插件。

## 本次审阅（2026-12-27）

| 稳定版本 | 本机验证与适配 |
| --- | --- |
| [agent-browser 0.45.1](https://github.com/vercel-labs/agent-browser/releases/tag/v0.45.1) | 对照 npm 与 Git 树逐文件校验核心资料，保留本地会话模板。用专属会话、交互快照和 `--observe --json` 点击按钮，检查返回的观察数据并再次读取按钮。 |
| [Chrome DevTools MCP 1.17.0](https://github.com/ChromeDevTools/chrome-devtools-mcp/releases/tag/chrome-devtools-mcp-v1.17.0) | 默认清单 38 项。实测 `take_snapshot` 拒绝旧 `selector`，使用数字 `pageId` 获取 UID、点击并核验状态。自定义轨道与整窗录制只核对了参数，未录屏。 |
| [Playwright MCP 0.0.88](https://github.com/microsoft/playwright-mcp/releases/tag/v0.0.88) | 默认清单 25 项。在隔离上下文中按按钮 ref 点击，确认快照 r1 → r2。区分客户端输出子目录与共享追踪路径，未模拟崩溃。 |
| [Modern Web Guidance 1.0.5](https://github.com/GoogleChrome/modern-web-guidance/releases/tag/v1.0.5) | 试跑分类、搜索和检索，验证 `rating`、`element-shape`。审查作者库的表单、样式及示例变化，未分发指南正文。 |

四个运行时均在临时目录验证。网页使用本机回环地址与合成数据，
未连接用户的登录会话。浏览器基础检查覆盖 7 个目标，复查均为 `current`。
宿主内置工具仍以实际提供的接口为准，本次没有更新客户端应用。
