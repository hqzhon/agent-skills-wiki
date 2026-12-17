# motionforge（编码 agent 写代码做动态设计视频：脚本、配音对时、2D/3D 场景、自动质检）

**Tags:** motion-graphics, explainer, voice-over, 2d, 3d, faceless-ugc, video-qa, skill-pack
**Source:** [@AKhomssi](https://x.com/AKhomssi/status/2132710745959989609) · 2026-12-15 13:34（Asia/Shanghai）
**Engagement:** 盘点帖 1 赞 / 1 收藏（「8 个把 Codex 变成视频工作室的 GitHub 项目」）。仓库 [aykutucesai/motionforge](https://github.com/aykutucesai/motionforge) 310★，MIT（调用的第三方工具各有许可证，见 THIRD_PARTY.md）。

## When to use
想让 Claude Code、Codex 或 Cursor 从一句描述做出完整的动态设计视频（讲解片、产品片、无出镜 UGC 广告），并希望 agent 自己写稿、对时配音、渲染并先自查时用。

## What it does
- 描述视频后，agent 写钩子和脚本，把每个词对齐到配音时间轴。
- 构建 2D 与 3D 场景，README 称有 100 种视觉风格。
- 渲染后先自检，再交给你看。
- `faceless-ugc` 技能为不想出镜的创作者和做 UGC 风格广告的品牌提供四种路线。
- 开工前检查依赖，缺什么会明确告诉你装什么。

## Recipe / links
- Claude Code 插件：`/plugin install motionforge@motionforge`
- 或 `git clone https://github.com/aykutucesai/motionforge`
- 示例 Skill：[skills/faceless-ugc/SKILL.md](https://github.com/aykutucesai/motionforge/blob/main/skills/faceless-ugc/SKILL.md)

## Why it made the cut
有 SKILL.md、插件安装方式和多语言 README，流程覆盖脚本、配音、渲染到自检，310★，MIT。同帖其余项目（GiveMotion、OpenMontage、cinetic）已收录。
