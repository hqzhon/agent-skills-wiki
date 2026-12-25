# video-prompting-skill（面向主流视频模型的文生/图生视频提示词与角色一致表 Agent Skill）

**Tags:** video, prompting, text-to-video, image-to-video, character-sheet, veo, seedance, minimax, wan, ltx, apache-2.0, skill
**Source:** [@dking_ai](https://x.com/dking_ai/status/2136362374198358253) · 2026-12-25 15:24（Asia/Shanghai）
**Engagement:** 🔖1。仓库 [Square-Zero-Labs/video-prompting-skill](https://github.com/Square-Zero-Labs/video-prompting-skill)（209★，Apache-2.0）。

## When to use
需要为特定视频生成模型起草或打磨文生视频（T2V）、图生视频（I2V）提示词，或在进入 I2V 流程前先产出多角度/多表情的一致性角色参考图提示词时使用。

## What it does
- **按模型路由的专属提示词规范**：在 `video-prompting/references/models/` 下维护各视频模型的提示词写法差异，覆盖 MiniMax H3、Seedance 2.0/2.5/2.6、LTX-2/2.3/2.5、Veo 3/3.1、Wan 2.2、Wan Animate 2 与 Ovi。
- **角色一致性前置工作流**：内置 `character-sheets.md`，覆盖可复用三视图（turnaround sheets）、表情与道具标注表、衔接 I2V 的场景静帧交接提示词，以及真人一致性写实身份表。
- **纯提示词工程职责单一**：本身不消耗或绑定生成额度，只通过 `video-prompting/SKILL.md` 引导 Agent 输出贴合目标模型语法的高质量提示词。

## Recipe / links
- Repo: https://github.com/Square-Zero-Labs/video-prompting-skill
- SKILL.md: https://github.com/Square-Zero-Labs/video-prompting-skill/blob/main/video-prompting/SKILL.md
- Character sheets workflow: https://github.com/Square-Zero-Labs/video-prompting-skill/blob/main/video-prompting/references/workflows/character-sheets.md

## Why it made the cut
209★、Apache-2.0 开源，精准解决「同一套提示词跨视频模型水土不服」的痛点，结构清晰（入口 `SKILL.md` + 分模型参考库 + 角色一致表工作流），开箱即用。
