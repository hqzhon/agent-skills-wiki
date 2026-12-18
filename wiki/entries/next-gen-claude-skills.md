# Next-Gen Claude Skills（9 大领域 43 个开源工程师工作流 Claude Skills + 20 个打包插件）

**Tags:** coding, engineering, qa, devops, security, claude-code, skill-pack
**Source:** [@CY160909](https://x.com/CY160909/status/2133781299643199994) · 2026-12-18 12:28（Asia/Shanghai）
**Engagement:** ❤️3 🔁0 🔖4。仓库 [suhanr/next-gen-claude-skills](https://github.com/suhanr/next-gen-claude-skills)（MIT）。

## When to use
想按需给 Claude Code / Claude.ai 补齐某一环的工程规矩（如全栈先摸清结构再验证、QA 覆盖边界与权限且禁报未跑测试、架构/数据库/安全审计/性能优化/运维），而不是塞一堆空泛专家人设时。

## What it does
- 收录 43 个独立目录的原创 `SKILL.md`，横跨软件工程、AI Agent 与 MCP、安全与 DevOps、研究、数据、教育、商业、视频剪辑/动效、设计与 Web 9 大领域
- 支持仅安装核心 43 个原创技能（`--core`），也支持通过 Claude Code 插件市场一并加载 20 个开源插件
- 带 CI 校验工作流（`validate.yml`）与在线浏览目录站，方便按需挑选单个技能导入

## Recipe / links
- 仓库：https://github.com/suhanr/next-gen-claude-skills
- 仅装原创 43 技能：`curl -fsSL https://raw.githubusercontent.com/suhanr/next-gen-claude-skills/main/install.sh | bash -s -- --core`
- Claude Code 插件市场：`/plugin marketplace add suhanr/next-gen-claude-skills` 后 `/plugin install next-gen-skills@next-gen-skills`

## Why it made the cut
满足 ①②③：技能粒度清晰、带 CI 校验与 `--core` 按需安装选项，MIT 开源可直接拆解复用。
