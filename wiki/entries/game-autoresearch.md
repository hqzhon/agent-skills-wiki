# Game Autoresearch（把游戏变成可训练的研究环境）

**Tags:** gamedev, reinforcement-learning, simulation, skill
**Source:** [@kzdagoof](https://x.com/kzdagoof/status/2128260314898866671) · 2026-12-03 06:49（Asia/Shanghai）
**Engagement:** 作者第一方介绍帖 80 赞 / 59 收藏 / 11 转。技能在 [gameautoresearch/gameautoresearch.github.io](https://github.com/gameautoresearch/gameautoresearch.github.io/tree/main/.agents/skills/game-autoresearch) 的 `.agents/skills/game-autoresearch/SKILL.md`。页面仓 HTML 中可见 MIT 字样；本轮未读到可靠的 GitHub 星数。

## When to use
要把一款游戏变成可做自主游戏 AI 研究的环境：本地反编译成快速 Rust 模拟器、包装已有网页/原生/开源游戏，或自带环境，再搭可视化回放、在训之前先测吞吐量，并按预算或目标性能迭代时用。

## What it does
一份相当长的 `SKILL.md`（约 16 KB）定义了模型无关的工作流：

- 把游戏做成高吞吐研究环境（本地 Rust 模拟器，或包装现有游戏）
- 用子 agent 搭基于游戏原素材的本地 HTML 可视化回放验证器
- 尽早在 Modal 上优化/基准训练速度（默认提到 L40S / H100）
- 用 PPO、脚本教师 / 行为克隆等做引导，并由 agent 按游戏改方法
- 在预算或目标性能契约下迭代

介绍帖的说法是：指向你的游戏、设一个有野心的 `/goal`，然后开跑。

## Recipe / links
- 技能目录：https://github.com/gameautoresearch/gameautoresearch.github.io/tree/main/.agents/skills/game-autoresearch
- 可按 agent 习惯把该 `SKILL.md` 目录装进技能文件夹。训练会用到云端 GPU（README/技能里提到 Modal），注意费用与环境准备。

## Why it made the cut
第一方介绍帖互动明确，公开 `SKILL.md` 步骤完整、场景清楚。仓库是 GitHub Pages 仓而不是独立技能仓，装法和依赖要按目录自己接；本轮也没读到星数，不单靠热度收录。
