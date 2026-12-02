# OpenAI Plugins（官方：Codex 插件与技能示例）

**Tags:** official, openai, codex, plugins, skill-pack
**Source:** [@achxvi](https://x.com/achxvi/status/2128036455368774050) · 2026-12-02 16:00（Asia/Shanghai）
**Engagement:** 出现在官方技能仓盘点中（该帖 2 赞 / 1 收藏），不是 OpenAI 官方发帖 · [openai/plugins](https://github.com/openai/plugins) · 8,515★ · 仓根目录未见 LICENSE · 2026-11-18 仍有推送

## When to use
要用 Codex 装官方或合作方插件（技能、MCP、commands、hooks），或对照范例给 Codex 写 skill-only / 完整插件的时候。不要再把已弃用的 [openai/skills](https://github.com/openai/skills)（仍约 29,276★）当作当前安装来源。

## What it does
OpenAI 官方维护的 Codex 插件示例集。每个插件在 `plugins/<name>/` 下，带必需的 `.codex-plugin/plugin.json`，可选附带 `skills/`、MCP、agents、commands、hooks 和资源。默认 marketplace 指向 `plugins/`。仓库里较完整的例子包括 Figma（设计系统与 Code to Canvas）、Notion（规划/调研/会议）、iOS / macOS / Web 应用构建、Expo、Netlify、Remotion、Google Slides 等。

已弃用的 `openai/skills` 仍可作历史目录查阅：其中 `.system` 技能会随新版 Codex 自动安装，curated / experimental 需用旧的 skill-installer；README 现已把人导向本仓库和 [Build plugins](https://developers.openai.com/codex/plugins/build) 指南。

## Recipe / links
- 当前官方仓：[openai/plugins](https://github.com/openai/plugins)（8,515★；根目录未见 LICENSE；2026-11-18 仍有推送）
- 已弃用目录：[openai/skills](https://github.com/openai/skills)（约 29,276★；许可证写在各技能目录的 `LICENSE.txt`）
- 文档：[Using skills in Codex](https://developers.openai.com/codex/skills) · [Build plugins](https://developers.openai.com/codex/plugins/build)
- 按 Codex 插件流程从 marketplace 安装，或对照 `plugins/` 下的范例自建

## Why it made the cut
OpenAI 官方、文档和插件清单清楚。本窗只出现在盘点帖里，原帖链到的是已弃用的 `openai/skills`；核实后改为收录当前的 `openai/plugins`。与已有的 [Hugging Face Skills](huggingface-skills.md)、[Gemini API Skills](gemini-skills.md) 同类，属于此前漏掉的官方实验室包。
