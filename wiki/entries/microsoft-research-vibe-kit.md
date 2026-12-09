# Microsoft Research Vibe Kit（微软研究院官方：Aurora / MatterGen / BioEmu / Dayhoff / Promptions 5 个科研技能）

**Tags:** official, microsoft, microsoft-research, science, materials-science, mattergen, weather, aurora, protein, bioemu, dayhoff, prompt, skill-pack
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2130506474476708337) · 2026-12-09 11:35（Asia/Shanghai）（介绍 MatterGen 技能的帖子；安装命令在同作者[回复](https://x.com/CommunismHaruh1/status/2130506498765885751)）
**Engagement:** 介绍帖 11 赞 / 5 收藏；仓库 [microsoft/vibe-kit](https://github.com/microsoft/vibe-kit) 38★ / 7 forks，LICENSE 为 MIT（GitHub 标 NOASSERTION），最近推送 2026-05-20。

## When to use
想让编码助手按微软研究院项目的推荐流程干活时：
- **MatterGen**：给定目标性质（带隙、体积模量、磁密度、HHI 等）用扩散模型生成无机晶体候选，再交给 MatterSim 做原子级预筛；介绍帖的重点就是「先定义想要的性质，再找可能满足的材料」。
- **Aurora**：地球系统基础模型，做天气、空气质量、海浪预测。
- **BioEmu / Dayhoff**：蛋白质构象系综生成与动力学分析；蛋白质序列生成与突变打分。
- **Promptions**：动态控件生成与结构化提示中间件。

## What it does
- `skills/` 下 5 个技能，每个含 `SKILL.md`（写明何时激活）、README、`docs/` 分步指南和 `assets/` 示例。
- MatterGen 技能的工作流：先读 `docs/about-mattergen.md` 了解背景 → 跑 `docs/prototype.md` 本地 Web UI（demo 模式不需 Azure）→ 脚本化用 `docs/quick-start.md`（本地 CUDA + Hydra 配置 + 托管 REST）→ 按 `docs/application-patterns.md` 选场景 → 自定义性质 / 数据看 `docs/data-integration.md` → 性能调优看 `docs/performance-guide.md`。
- 明确边界：只做生成、评估和 adapter 微调，DFT 级物理验证不在范围内，应交给计算化学团队。
- 本地路径需 Python 3.10（3.11+ 会破坏 `torch_cluster` wheel）、CUDA GPU（推荐 16 GB 显存）、Git LFS；Windows 走 WSL2。

## Recipe / links
- Repo: https://github.com/microsoft/vibe-kit
- 单个技能：`npx skills add microsoft/vibe-kit/skills/msresearch-mattergen`（介绍帖回复写的是 `npx skills add microsoft/vibe-kit --skill msresearch-mattergen`）
- 其他技能把路径末段换成 `msresearch-aurora`、`msresearch-bioemu`、`msresearch-dayhoff`、`msresearch-promptions`

## Why it made the cut
微软研究院官方技能包，MIT；MatterGen 技能有清晰的分步文档路由、前置条件和范围边界（不做 DFT 验证）。介绍帖说明了「按性质反推结构」的用法。注意仓库最近推送停在 2026-05-20，装前确认与当前 MatterGen 版本是否一致。
