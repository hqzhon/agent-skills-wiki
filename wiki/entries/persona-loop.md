# persona-loop（AI 角色人设调到「像人在说话」）

**Tags:** persona, character, roleplay, prompt, evaluation, chinese, skill
**Source:** [@ASMD_BLSH](https://x.com/ASMD_BLSH/status/2130177553713279385) · 2026-12-08 13:48（Asia/Shanghai）
**Engagement:** 源帖刚发、几乎无互动；仓库 [Eas00000n/persona-loop](https://github.com/Eas00000n/persona-loop) 143★ / 14 forks（12-06 建仓），MIT。

## When to use
要写、调或修 AI 角色人设（system prompt）——陪伴 bot、VTuber 式账号、角色扮演、社媒回复人设——而它「太 AI 了」「像客服」「人设不稳 / OOC」时用。需要扮演角色那个模型的 OpenAI 兼容 API（DeepSeek / OpenAI / OpenRouter / 本地 Ollama 均可）。

## What it does
- 循环：起草人设 v0 → 建场景集 → 写 reviewer 简报 → 用真正上线的模型生成 200+ 条回复 → lint → 看不到人设的 reviewer 逐条盲审（「真人会这么说吗」）→ 定位是人设里哪一句导致的口癖 → 打补丁 → 再来，直到可量化的门槛通过。
- 每隔几轮请真人花约十分钟盲测；最后用一组从未参与调优的封存场景验收；新版不如旧版就回退。
- 标准模式每轮 240 条场景 / 6 个 reviewer（误差约 ±5 分），轻量模式 120 条 / 3 个（约 ±7 分）；脚本把不确定度和分数一起打印。
- 仓库附一次完整真实运行（examples/ali-catcafe）。API key 只从环境变量读取（`PERSONA_BASE_URL` / `PERSONA_MODEL` / `PERSONA_API_KEY`）。

## Recipe / links
- Repo: https://github.com/Eas00000n/persona-loop（MIT）
- 安装：对 agent 说「安装这个 skill：https://github.com/Eas00000n/persona-loop ，照仓库里的 INSTALL.md 做」（Claude Code / Codex 实测，其余客户端按文档目录）
- 调用：「用 persona-loop 帮我调一个人设：……」；已有人设直接贴进去。

## Why it made the cut
SKILL.md 步骤完整（9 步循环 + 停止条件 + 交付物），场景清楚，自带真实运行数据可验证，并诚实写明 reviewer 是模型、不能代表真实受众。注意每轮开销主要在 reviewer token。
