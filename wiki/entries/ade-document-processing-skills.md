# ADE Document Processing Skills（LandingAI 官方：把复杂文档抽成可追溯结构化数据）

**Tags:** official, landingai, documents, extraction, ocr, skill
**Source:** [@adnan_hashmi](https://x.com/adnan_hashmi/status/2127417201019810209) · 2026-11-30 22:59（Asia/Shanghai）
**Engagement:** 介绍帖 7 赞 / 4 收藏；仓库 [landing-ai/ade-document-processing-skills](https://github.com/landing-ai/ade-document-processing-skills) 现 71★ / 16 forks，MIT。2026-03 建仓，本窗仍有推送。

## When to use
编码 agent 要把复杂、真实世界的 PDF / 文档解析、抽取、分类或拆分，并组成可审计的处理流水线时用。走 LandingAI 的 Agentic Document Extraction（ADE）REST API 或官方 Python / TypeScript 库，不需要自己准备模板或再训模型。必须有 [VISION_AGENT_API_KEY](https://va.landing.ai/settings/api-key)（官方写明免费试用、无需信用卡）；用量与计费以 LandingAI 为准。

## What it does
官方可加载技能，教 agent 如何调用 ADE 做解析、抽取、分类、拆分，以及如何把这些步骤拼成流水线。Claude Code 可按插件安装；也可把 `plugins/ade-document-processing/skills/document-extraction` 拷到项目或 `~/.claude/skills/`。技能会按需安装 `landingai-ade` 等依赖。

## Recipe / links
- Repo: https://github.com/landing-ai/ade-document-processing-skills（71★，MIT）
- Claude Code：

```
/plugin marketplace add landing-ai/ade-document-processing-skills
/plugin install ade-document-processing@ade-document-processing-skills
```

- 手动安装：克隆后把 `plugins/ade-document-processing/skills/document-extraction` 拷到项目 `.claude/skills/` 或 `~/.claude/skills/`。
- 在项目根目录配置：

```bash
echo 'VISION_AGENT_API_KEY=your_key' >> .env
```

密钥在 [LandingAI 设置页](https://va.landing.ai/settings/api-key) 申请。

## Why it made the cut
厂商官方包，有可加载 SKILL.md、插件安装路径和明确的密钥前置条件。仓库维护时间较长，本窗仍在推送。和通用 OCR / 解析技能不同，这条绑定 ADE 的可追溯抽取。必须写明依赖商业 API（有免费试用）。
