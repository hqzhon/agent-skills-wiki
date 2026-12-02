# fal.ai Skills（社区：genmedia CLI 与模型配方）

**Tags:** fal, community, image, video, 3d, genmedia, skill-pack
**Source:** [@achxvi](https://x.com/achxvi/status/2128036455368774050) · 2026-12-02 16:00（Asia/Shanghai）
**Engagement:** 出现在官方技能仓盘点中（该帖 2 赞 / 1 收藏）· [fal-ai-community/skills](https://github.com/fal-ai-community/skills) · MIT · 288★

## When to use
要用编码 agent 通过 fal.ai 做图像、视频、3D 或音频生成：先发现 endpoint、看 schema、调用并下载结果，或按品类选模型和提示词配方的时候。

## What it does
`fal-ai-community` 维护的 fal.ai 技能包（不是 `fal-ai/skills`：该路径 404）。默认执行层是 [genmedia CLI](https://github.com/fal-ai-community/genmedia-cli)：列模型、查 schema、运行、轮询、上传、定价。其余技能是知识层：`model-routing`、`fal-models-catalog`（十种模态的 endpoint 精选）、`fal-prompting`（Kling / GPT Image 等家族提示词）、`fal-recipes`（电影摄影、角色、口型、虚拟试穿等管线）。兼容 Claude.ai Projects、Claude Code 及其他社区技能格式。

## Recipe / links
- 仓库：https://github.com/fal-ai-community/skills （MIT，版权页写 fal.ai，288★）
- 相关 CLI：https://github.com/fal-ai-community/genmedia-cli
- 安装：将 `skills/` 拷入 agent 技能目录，或 `npx skills add fal-ai-community/skills`（以 README 为准）；调用模型需 fal API 密钥

## Why it made the cut
有可加载的 `SKILL.md` 目录、明确的 CLI 执行路径和配方，许可证清楚。本窗盘点把它写成「fal 官方」，但 GitHub 上可访问的是社区 org 仓，已在条目中标明；不要把它当成 `fal-ai` 官方 org 下的同名仓库。
