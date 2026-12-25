# Agent Skills for Symfony（Symfony / Doctrine / PHPUnit 工程规范与排障 Skill 套件）

**Tags:** symfony, php, doctrine, phpunit, semver, claude-code, plugin, evals, mit, skill
**Source:** [@jul6art](https://x.com/jul6art/status/2136046155339333849) · 2026-12-24 18:27（Asia/Shanghai）
**Engagement:** ❤️0 🔖0。仓库 [jul6art/agent-skills-for-symfony](https://github.com/jul6art/agent-skills-for-symfony)（v1.0.0，MIT）。

## When to use
在真实 Symfony 项目中让 Coding Agent 查配置真实生效值、追踪某个 Doctrine 字段的所有写入点、用项目内置生成器新增 Entity/字段、清理隐藏弃用告警或发 Bundle 版本时使用，纠正模型“只看单个 YAML 或只搜 setter 就下结论”的坏习惯。

## What it does
- **6 个文档驱动的专项 Skill**（不夹带个人风格或额外业务依赖）：
  - `symfony-config-truth`：查明某项配置在生产/指定环境的最终真实值及其覆盖来源（含 Bundle 默认与编译期覆盖）。
  - `symfony-who-writes`：追踪实体字段的每一处写入（DQL、原生 SQL、生命周期回调、Bundle 等），判断字段能否安全删除。
  - `symfony-entity`：遵循项目现有生成器添加 Entity 或字段（含管理后台等配套代码）。
  - `symfony-deprecations`：从源头清除显式与隐藏弃用，为大版本升级（如 Symfony 9）做准备。
  - `symfony-bundle-release` 等：按 SemVer 与变更日志规范发布 Bundle。
- **前后对比评测把关**：作者对每条 Skill 做有无技能对照测试（如配置真实值查询：Haiku 5.5 从 0% 提到 100%，Sonnet 5.6 从 67% 提到 100%），未证明有效的技能不发布。
- **双生态安装**：支持 Claude Code 插件市场一键安装，也支持通过 Composer 接入 Symfony AI Mate。

## Recipe / links
- Repo: https://github.com/jul6art/agent-skills-for-symfony
- Install (Claude Code): `/plugin install symfony --marketplace jul6art/agent-skills-for-symfony`
- Install (Symfony AI Mate): `composer require --dev jul6art/agent-skills-for-symfony && vendor/bin/mate discover`

## Why it made the cut
面向后端框架真实痛点的克制型技能包：只教官方文档实践、每条都有前后对照评测把关，既可自动触发也可按 `/symfony:<skill>` 显式调用。
