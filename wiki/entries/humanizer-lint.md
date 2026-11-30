# humanizer-lint（本地去 AI 腔文案检查器）

**Tags:** writing, linter, anti-slop, multilingual, skill
**Source:** [@achromaticqod6](https://x.com/achromaticqod6/status/2127366655777116439) · 2026-11-30 19:38（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞（作者称刚拉到本地实测）；仓库 [yanstd888/humanizer-lint](https://github.com/yanstd888/humanizer-lint) 现 117★ / 18 forks，MIT。2026-10-30 建仓，本窗前一天仍有推送。

## When to use
写完文档、博客、产品文案或代码注释后，想用确定性的本地检查器标出套话、句长单调和措辞重复，再按命中处改，而不是让模型「再写得像人一点」。它只检查、不自动改写，也不是 AI 检测器，不能用来证明「这是人写的」。和已收录的 [Humanizer](humanizer.md)（按 26 种痕迹改写）、[Anti-Slop](anti-slop.md)（四步改写 + Python 检查器循环）、[Humanizer-zh](humanizer-zh.md) / [no-ai-slop](no-ai-slop.md) 同属去写作 AI 味，但不是同一仓库：这边是零依赖的 Node CLI，带 8 种语言规则包和给 agent 的闭环技能。

## What it does
先去掉常见非正文 Markdown，再组合词表、句长节奏、段落对称、重复压缩，以及可选的 voice profile，打出 0–100 分；失败时退出码为 1。规则包覆盖英语、印尼语、西班牙语、马来语、法语、德语、葡萄牙语和中文；其他语言只有实验性、未校准的节奏诊断。可输出终端、JSON、SARIF 和 GitHub Actions 注释，也可在 CI 里跑。分析在本地完成，不上传文本。

闭环用法：先装技能，起草时不改事实，再跑 `node <skill_dir>/scripts/analyze.mjs --stdin --json`，只改被标出的句子，然后复检。

## Recipe / links
- Repo: https://github.com/yanstd888/humanizer-lint（117★，MIT）
- 技能安装：

```bash
npx skills add yanstd888/humanizer-lint
```

- 只跑 CLI（不必先全局安装）：

```bash
npx humanizer-lint --file draft.md --lang zh
```

- 列表页：https://skills.sh/yanstd888/humanizer-lint

## Why it made the cut
有可加载技能和可跑的本地检查器，使用场景清楚，并写明「只检查、不当检测器」。117★ 不算高，但和目录里偏改写的 Humanizer / Anti-Slop 形成互补，不是换了个地址的同一工具。
