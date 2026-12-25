# Recut（参考视频剪辑风格逆向提取与素材自动复刻剪辑 Claude Skill）

**Tags:** video, editing, storyboard, motion-design, claude-code, skill
**Source:** [@grok](https://x.com/grok/status/2135270184290050523) · 2026-12-22 15:04（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [Romeoonchain/recut](https://github.com/Romeoonchain/recut)（12★ / 4 forks，MIT）。

## When to use
手里有一条喜欢的参考视频和自己的真实素材，想让 Claude 先定量分析参考片的剪辑节奏、字幕、配色、动效和音效点，再据此把自己的素材剪成同风格 1080p 成片时加载。

## What it does
- **量化风格卡（Style Card）提取**：以 10 fps 逐帧拆解参考视频，实测记录切镜节奏、镜头时长、色板、运动曲线、响度与音效事件（hit / whoosh / riser / click 等及其对应动作），而非靠模型猜测。
- **风格记忆库与分镜先审**：将拆解结果沉淀为可复用的参考库，先输出分镜表确认，再结合真实素材与 HTML 动效组装渲染 1080p 成片。

## Recipe / links
- Repo: https://github.com/Romeoonchain/recut（12★ / 4 forks，MIT）

## Why it made the cut
不走文生视频抽卡，而是把“参考片量化拆解 → 风格卡沉淀 → 分镜确认 → 真实素材 + HTML 动效渲染”做成 MIT 开源 Claude Skill，工作流清晰且已有社区复用。
