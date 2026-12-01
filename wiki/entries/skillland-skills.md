# Skillland Skills（给 SKILL.md 打分、修好、再建新的）

**Tags:** lint, validator, skill-authoring, quality, skill-pack
**Source:** [@Ryrenz](https://x.com/Ryrenz/status/2127766930484310508) · 2026-12-01 22:09（Asia/Shanghai）
**Engagement:** 本窗为第三方介绍帖（3 赞 / 4 收藏）；仓库 [skillland-io/skills](https://github.com/skillland-io/skills) 现 161★ / 4 forks，MIT，有 CI。2026-11-25 建仓，2026-11-30 仍有推送。配套 [skillland-io/skill-validator](https://github.com/skillland-io/skill-validator) 11★、[`@skillland/validator`](https://www.npmjs.com/package/@skillland/validator) 与 [check-action](https://github.com/skillland-io/check-action)（2★）均为 MIT。此前多轮 Watch「等公开的 MIT CLI / Action 仓库」。

## When to use
要检查、修改或新写一份 agent skill（`SKILL.md`）是否符合 Agent Skills 规范和 Anthropic / OpenAI / Cursor 官方文档时用。适合「给我的 pdf-forms 技能打分 / 修到 A / 用 Skillland 建一个写发版说明的技能」。分数衡量的是结构和合规，不保证技能在真实任务上好用，改完仍要在实际任务里试一次。

## What it does
三个可加载技能，本身不内嵌规则副本，而是调用钉死版本的官方校验 CLI（`npx -y -p @skillland/validator@0.7.0 skillland check`，需 Node 20+），规则更新随技能包发版到来：

- `skillland-validate`：只报告分数、等级和每条发现（带规则页），不改文件；你说「检查/评审某个 skill」时会自行启动
- `skillland-fix`：编辑技能并反复检查直到拿到 A；不会自行启动，需按名调用
- `skillland-build`：按 [skill builder](https://skillland.io/validate/builder) 的问题收集需求，把文件夹写到 agent 的 skills 目录，再跑检查

每条规则都引用它所依据的官方原文（规范、各家文档、Anthropic/OpenAI 校验脚本、NVIDIA SkillEvaluator、OWASP Agentic Skills Top 10）。等级大致是 A 90+、B 80+，以此类推。本仓 CI 要求分数不低于 90。技能默认不预授权工具，运行校验命令前 agent 会先询问。

## Recipe / links
- 技能仓：https://github.com/skillland-io/skills（161★，MIT）
- 安装：`npx skills add skillland-io/skills`
- Claude Code 插件：`/plugin marketplace add skillland-io/skills` → `/plugin install skillland@skillland`（插件里命令带 `skillland:` 前缀，例如 `/skillland:skillland-fix`）
- 校验器：https://github.com/skillland-io/skill-validator · `npx -p @skillland/validator skillland check ./my-skill`
- CI：[skillland-io/check-action](https://github.com/skillland-io/check-action)
- 网站：[skillland.io/tools/skills](https://skillland.io/tools/skills) · 浏览器校验：[skillland.io/validate](https://skillland.io/validate)

## Why it made the cut
此前只看到评分站和预告中的 CLI，本窗确认 MIT 技能包、校验器和 GitHub Action 均已公开，161★ 且有 CI。和已收录的 [Ratchet](ratchet.md)（把可检查规则编成钩子）、[Skill Lens](skill-lens.md)（查哪一份 SKILL.md 真正生效）、[agnix](agnix.md)（配置 lint）互补：这条专门按官方原文给技能打分并改到 A。
