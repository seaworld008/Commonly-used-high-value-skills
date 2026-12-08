# 多模态内容 / Multimodal Media

> This file is generated from the skill tree. Update source skills and rerun `python3 scripts/generate_category_readmes.py`.

聚焦图像、音频、视频、截图、摘要与转写的多模态生产力技能集合。

当前分类共 **13** 个技能。

## 推荐先看

- [imagegen](./imagegen/) - 用于生成、编辑和迭代图像内容与视觉素材。
- [live-panel](./live-panel/) - 将系统架构和数据流 JSON 配置渲染为动态面板 HTML 或 MP4。
- [sora](./sora/) - 用户需要 Sora 视频工作流时，通过附带的 API CLI 生成、改编（remix）、查看、下载或删除 Sora 视频。
- [speech](./speech/) - 将文本转换为旁白、配音和批量语音文件。

## 技能总览

| 技能 | 简介 | 目录 | 详情 |
|------|------|------|------|
| `clay` | 生成和优化面向目标引擎的三维模型及纹理资产。 | [目录](./clay/) | [SKILL.md](./clay/SKILL.md) |
| `gpt-image2` | 让 Codex 通过本地配置的 gpt-image-2 兼容画图服务生成图片，支持提示词、参考图、比例、清晰度和本地保存。 | [目录](./gpt-image2/) | [SKILL.md](./gpt-image2/SKILL.md) |
| `hyperframes-animation` | 为 HyperFrames 合成制作并验证可逐帧重现的动画、节奏和转场。 | [目录](./hyperframes-animation/) | [SKILL.md](./hyperframes-animation/SKILL.md) |
| `hyperframes-creative` | 从需求出发制作 HyperFrames 原创视频，涵盖分镜、素材、字幕与渲染验收。 | [目录](./hyperframes-creative/) | [SKILL.md](./hyperframes-creative/SKILL.md) |
| `imagegen` | 用于生成、编辑和迭代图像内容与视觉素材。 | [目录](./imagegen/) | [SKILL.md](./imagegen/SKILL.md) |
| `live-panel` | 将系统架构和数据流 JSON 配置渲染为动态面板 HTML 或 MP4。 | [目录](./live-panel/) | [SKILL.md](./live-panel/SKILL.md) |
| `remotion-video` | 制作和修复 Remotion 视频，以帧时间线、抽帧检查和媒体元数据验证交付结果。 | [目录](./remotion-video/) | [SKILL.md](./remotion-video/SKILL.md) |
| `screenshot` | 用户明确要求桌面或系统截图（全屏、指定应用或窗口、像素区域），或专用工具无法截取而需系统级捕获时使用。 | [目录](./screenshot/) | [SKILL.md](./screenshot/SKILL.md) |
| `sketch` | 图像生成代码、提示优化、批量生成和成本估算。 | [目录](./sketch/) | [SKILL.md](./sketch/SKILL.md) |
| `sora` | 用户需要 Sora 视频工作流时，通过附带的 API CLI 生成、改编（remix）、查看、下载或删除 Sora 视频。 | [目录](./sora/) | [SKILL.md](./sora/SKILL.md) |
| `speech` | 将文本转换为旁白、配音和批量语音文件。 | [目录](./speech/) | [SKILL.md](./speech/SKILL.md) |
| `tone` | 生成和处理游戏音效、音乐及语音资产。 | [目录](./tone/) | [SKILL.md](./tone/SKILL.md) |
| `transcribe` | 用于将音频或视频中的语音转写为文本，并可结合说话人分离和已知说话人提示。 | [目录](./transcribe/) | [SKILL.md](./transcribe/SKILL.md) |

## 维护方式

- 新增技能时保持 `skills/<category>/<skill-name>/SKILL.md` 结构。
- 若技能有 `scripts/`、`references/`、`assets/`，优先复用并保持说明同步。
- 修改分类内容后可重新运行：`python3 scripts/generate_category_readmes.py`
