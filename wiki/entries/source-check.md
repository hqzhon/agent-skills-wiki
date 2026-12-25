# source-check（将 AI 生成文稿逐项比对个人笔记并标出幻觉承诺的只读 Claude Skill）

**Tags:** writing, verification, fact-checking, hallucination, audit, claude-code, skill
**Source:** [@EmreAlma_dwg](https://x.com/EmreAlma_dwg/status/2135642954874188091) · 2026-12-23 15:45（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [emrealmaa/source-check](https://github.com/emrealmaa/source-check)。

## When to use
使用 AI 辅助撰写资助申请（grant application）、商业提案、合同说明或严谨报告后，担心模型擅自塞入你从未做过的承诺、编造数据或日期，需要在提交前做逐项溯源核查时使用。

## What it does
- **逐项溯源比对**：提取文稿中的每一个数字、日期、名称与关键承诺，与你提供的个人原始笔记逐条对照，标出“原文无依据 / AI 自行添加”的内容。
- **外部事实补验**：对笔记之外涉及的公共事实进行联网核验，输出清晰的标注结果。
- **严格只读不改稿**：绝不擅自重写或覆盖你的原稿，只给出可审计的差异与风险标记，把最终修改权留给人类。

## Recipe / links
- Repo: https://github.com/emrealmaa/source-check
- 安装：
  ```bash
  npx skills add emrealmaa/source-check
  ```

## Why it made the cut
切口极小但直击高风险写作场景（基金申请/正式提案）的核心痛点——AI 幻觉承诺；“只标记不改稿”的设计边界非常克制且可复用。
