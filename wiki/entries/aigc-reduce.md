# AIGC Reduce（中英文双轨学术论文去 AI 味与三轮降重 Skill）

**Tags:** academic, writing, paper, humanizer, aigc, chinese, english, claude-code, codex, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2135352154949026205)（仓库回复：[2135352155569819840](https://x.com/IntimacyLabX/status/2135352155569819840)）· 2026-12-22 20:30（Asia/Shanghai）
**Engagement:** ❤️166 🔁38 🔖191。仓库 [xiaofenggan01/aigc-reduce](https://github.com/xiaofenggan01/aigc-reduce)（MIT）。

## When to use
降低中文或英文学术论文的 AIGC 查重率与模板化 AI 痕迹，同时严守学术书面语体、不篡改数据、引用和专业术语时加载（支持 Claude Code 与 Codex）。

## What it does
- **中英双轨独立处理**：中文轨针对知网 3.0 / 万方 / PaperPass / PaperPure 检测原理，内置 9 维度扫描与 72 个高频 AI 词识别；英文轨针对 Turnitin / GPTZero / Pangram / Copyleaks，内置语域下限（register floor）、机器事实门控与受保护片段（protected spans）。
- **三轮降重协议**：第一轮去除机械化表达与模板句式 → 第二轮注入自然书面学术特征（拒绝“降重 = 口语化”）→ 第三轮 Anti-AI 审计，核验原始事实、数据与参考文献未被篡改。
- **逐段对照审核**：支持输出修改前后对照表，便于作者逐条复核。

## Recipe / links
- Repo: https://github.com/xiaofenggan01/aigc-reduce（MIT，根目录含 `SKILL.md`）

## Why it made the cut
区别于通用 Humanizer 的一刀切口语化改写，明确拆分中英文学术检测机制并带三轮审计与事实保护门控，社区互动信号强（❤️166 🔖191）。
