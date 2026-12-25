# Claude Code Skills & Plugins（435 个跨领域生产级技能库 + 触发验证）

**Tags:** skill-pack, engineering, product, marketing, finance, compliance, claude-code, codex
**Source:** [@hsianghui](https://x.com/hsianghui/status/2134827997777797229) · 2026-12-21 09:47（Asia/Shanghai）
**Engagement:** ❤️3 🔁0 🔖6。仓库 [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills)（MIT）。

## When to use
需要按职能领域（工程、产品、营销、合规、财务、高管决策等）一次性引入经过自然语言触发测试的标准化技能包，并兼容 Claude Code 与 Codex / Cursor / Gemini CLI 等多客户端时使用。

## What it does
- 收录 435 个生产级技能（另含 137 个子 Agent、7 个角色与 188 个命令），按工程、产品、营销、法规 QA、财务与 C-suite 分类组织
- 对每个技能在自然语言提问下能否正确触发加载进行了实测，并在仓库 `VERIFIED.md` 中公开验证结果（SkillCheck Validated）
- 同时支持 Claude Code Plugin Marketplace 分域按需安装，以及通过 `npx skills add` 安装到 Codex、Gemini CLI、Cursor、OpenClaw、Hermes 等 12+ 编程 Agent

## Recipe / links
- 仓库：https://github.com/alirezarezvani/claude-skills
- Claude Code 安装：
```bash
/plugin marketplace add alirezarezvani/claude-skills
/plugin install engineering-skills@claude-code-skills
```
- 通用安装（Codex / Cursor / Gemini CLI 等）：
```bash
npx skills add alirezarezvani/claude-skills
```

## Why included
相比普通大杂烩列表，该库按岗位分包并公开 `VERIFIED.md` 触发实测记录，MIT 开源且多宿主一键安装体验完整。
