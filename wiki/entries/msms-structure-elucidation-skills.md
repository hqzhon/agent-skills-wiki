# MS/MS Structure Elucidation Skills（MIT Coley：质谱反推分子结构）

**Tags:** science, chemistry, mass-spectrometry, official-lab, skill-pack
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2128453111073411231) · 2026-12-03
**Engagement:** 介绍帖 5 赞 / 2 收藏（同线程另有懒人安装说明）；仓库 [coleygroup/msms-structure-elucidation.skills](https://github.com/coleygroup/msms-structure-elucidation.skills) 现 3★ / 0 forks，MIT，2026-12-02 仍有推送。16 个 `SKILL.md`。这是 MIT Coley 研究组的仓库，不是 Google DeepMind 的 [Science Skills](science-skills.md)（后者也涉及质谱解读博文，但不是同一包）。

## When to use
手头有实验串联质谱（MS/MS），想让 Codex 或 Claude Code 检索候选结构、用 ICEBERG 或 GLACIER 做谱图预测，并生成可交互的分子/碎片对照报告时用。需要按 `msms-setup` 配好计算环境和模型文件；部分预测依赖额外软件与模型，不是打开就能跑。输出是辅助解析，不是化学鉴定或临床结论。

## What it does
16 个技能覆盖环境准备、谱图预处理与检查、指纹与亚分子式、图谱库检索、denovo / 结构提案、证据复核和可视化等。安装时让 agent 读仓库的 `AGENTS.md` 并跟随 `msms-setup`。仓库提供公开演示和 `ms-pred` 里的示例谱图（如 `csf_unknown.ms`），不必一开始就自备数据。

## Recipe / links
- Repo: https://github.com/coleygroup/msms-structure-elucidation.skills（3★，MIT）
- 演示：https://coley.mit.edu/msms-structure-elucidation.skills/demo/msms-structure-elucidation/
- 安装提示词（README）：把 `Install and set up https://github.com/coleygroup/msms-structure-elucidation.skills for this project. Read its AGENTS.md and follow its msms-setup skill.` 发给 Codex 或 Claude Code
- 示例数据来自 https://github.com/coleygroup/ms-pred（临床示范谱图目录）
- 同线程懒人安装说明：https://x.com/CommunismHaruh1/status/2128453141696073942

## Why it made the cut
MIT Coley 组的可安装科研技能包，16 个 `SKILL.md`、MIT、头一天还有推送，安装和演示路径清楚。只有 3★，按机构来源和材料完整度收录，并标明计算依赖与低星状态。不要当成鉴定报告。
