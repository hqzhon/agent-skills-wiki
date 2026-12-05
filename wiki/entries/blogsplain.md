# blogsplain（把工程博客做成带动画图的分步课）

**Tags:** education, visualization, engineering-blogs, skill
**Source:** [@iamarpandey](https://x.com/iamarpandey/status/2129125609913913428) · 2026-12-05 16:07（Asia/Shanghai）
**Engagement:** 作者介绍 6 赞 / 1 收藏 / 1 回复；仓库 [amarlearning/blogsplain](https://github.com/amarlearning/blogsplain) 现 0★，MIT。2026-12-05 建仓，当日仍有推送。按可验证配方收录，星标还少。

## When to use
要把一篇偏难的工程博客（Discord / Stripe / Cloudflare / Uber 等）做成**能教会机制**的单页课时，而不是再压缩一版摘要时用。适合 Claude Code、Codex、Cursor、Gemini CLI 等能抓网页并跑 Python 3.12+ 的编码 agent。

抓不到全文时不要用：技能要求先保存原文，禁止凭记忆或其他摘要补课。

## What it does
根目录 [`SKILL.md`](https://github.com/amarlearning/blogsplain/blob/main/SKILL.md) 规定交付物是一份课程序列 JSON，以及一个可离线打开的单文件 HTML。每一步是一句结论、一段白话解释，再配一张从原文引用证据的动画图（架构、时序、状态、表格等）。目标是读者看完能向同事讲清机制。

仓库用标准库脚本校验 JSON 并渲染页面，声明无第三方依赖，并附 Discord / Stripe 等示例。

## Recipe / links
- Repo: https://github.com/amarlearning/blogsplain（0★，MIT）
- 技能：https://github.com/amarlearning/blogsplain/blob/main/SKILL.md
- 安装：
  ```bash
  # Claude Code
  /plugin install blogsplain --marketplace amarlearning/blogsplain

  # Codex / Cursor / Gemini CLI
  git clone https://github.com/amarlearning/blogsplain ~/.agents/skills/blogsplain
  ```
  然后把博文链接交给 agent，例如：「Explain this post visually: <url>」。

## Why it made the cut
有完整 `SKILL.md`、schema、渲染脚本和「先存原文、证据必须可引用」的护栏，使用场景清楚。本窗为作者介绍帖；仓库刚建、尚无星标，按可验证配方收录。
