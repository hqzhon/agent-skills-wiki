# Salesforce Skills and Plugins Library（Salesforce 官方：Apex / Flow / LWC / Agentforce 等开发技能与插件）

**Tags:** official, salesforce, apex, flow, soql, lwc, agentforce, crm, skill-pack, claude-code-plugin, codex-plugin
**Source:** [@shenge13993](https://x.com/shenge13993/status/2130985911446044953) · 2026-12-10 19:20（Asia/Shanghai）
**Engagement:** 介绍帖互动低（0 赞）；仓库 [forcedotcom/sf-skills](https://github.com/forcedotcom/sf-skills) 1,236★，Apache-2.0（`LICENSE.txt`，Copyright 2026 Salesforce, Inc.）。2025-11 建仓，2026-12-09 仍有推送。

## When to use
要让 Claude Code、Codex、Cursor、OpenCode 或 Agentforce Vibes 按 Salesforce 官方规范开发平台应用时用：写 Apex、搭 Flow 自动化、写 SOQL、做 Lightning Web Components / UI bundle、建对象与字段、配权限集，或做 Agentforce 智能体的设计、生成、测试与观测。按任务挑对应技能，不必整包加载。

与已收录的 [Revenue Cloud Skills Library](salesforce-revenue-cloud-skills.md) 不是同一仓：那条是 Salesforce Labs 的产品 / 定价 / 计费专项（32 个技能）；这条是 forcedotcom 官方的通用开发技能与插件库。

## What it does
- 仓库树里共 444 个 `SKILL.md`：顶层 `skills/` 269 个，`plugins/builder/` 各插件内 175 个。
- 顶层技能按前缀分领域，数量较多的有 service（72）、platform（48）、experience（42）、dx（30），另有 field、agentforce、omnistudio、consumer-goods、education、commerce、integration 等。
- 插件把技能和 agents、hooks、commands、MCP server 打包；Salesforce Development 插件提供从自然语言需求到部署 Lightning 应用的引导流程，README 附 Claude Code / Codex 演示录像。
- 官方提醒：技能和插件迭代很快，可能在版本间改名、重组或移除，不遵循 GA 平台 API 的稳定性保证，以仓库为准。

## Recipe / links
- Repo: https://github.com/forcedotcom/sf-skills
- 独立技能（OpenCode、Claude Code、Codex、Cursor 等）：
  ```bash
  npx skills add forcedotcom/sf-skills
  ```
- Claude Code — Salesforce Development 插件：[安装指南](https://developer.salesforce.com/docs/platform/salesforce-skills-plugins/guide/install-salesforce-development.html)
- Codex — Salesforce Development 插件：见 [插件 README 的 Codex 说明](https://github.com/forcedotcom/sf-skills/blob/main/plugins/builder/salesforce-development/README.md)，需要含 Codex manifest 的版本和 Codex CLI 0.145.0 或更新
- Agentforce Vibes：技能自动安装和更新
- 插件目录：[.claude-plugin/marketplace.json](https://github.com/forcedotcom/sf-skills/blob/main/.claude-plugin/marketplace.json)

## Why it made the cut
Salesforce 官方技能与插件库，覆盖 Apex / Flow / LWC / Agentforce 等开发流程，技能文件和安装路径都能在仓库核对；1,236★、Apache-2.0。本窗介绍帖互动低，按官方来源、可验证材料和清晰场景收录。部署到生产 org 前仍需人工审查 agent 的改动。
