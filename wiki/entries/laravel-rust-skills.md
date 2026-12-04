# Laravel Rust Skills（官方）

**Tags:** official, laravel, rust, backend, skill-pack
**Source:** [@taylorotwell](https://x.com/taylorotwell/status/2127837916684800372) · 2026-12-02 02:51（Asia/Shanghai）；v0.2.0 升级技能同见 [@taylorotwell](https://x.com/taylorotwell/status/2128647355293663243) · 2026-12-04 08:27（Asia/Shanghai）
**Engagement:** 最初介绍帖 230 赞 / 23 收藏 / 16 转 / 14 回复；v0.2.0 发布帖 271 赞 / 49 收藏 / 9 转 / 16 回复。应用骨架仓 [laravel/rust](https://github.com/laravel/rust) 现 2,340★ / 116 forks，MIT。同组织框架实现仓 [laravel/rust-framework](https://github.com/laravel/rust-framework) 先前记录为 197★，MIT。2026-10-05 建仓，2026-12-04 仍有推送。

## When to use
新建或迭代 Laravel Rust（Laravel for Rust，现为 0.x beta）应用，需要编码 agent 按**本机安装的那一版**框架文档来写路由、模型、校验、授权、队列/工作流、测试或 Inertia 前端，或把应用升级到新的框架版本时用。不要拿 Laravel PHP 或其它 Rust web 框架的习惯去猜 API。

## What it does
每个新应用在 `.agents/skills/` 自带 8 个按需加载的官方技能，根目录还有 `AGENTS.md` 与导入它的 `CLAUDE.md`：

- `writing-laravel-rust-apps`：先定位随框架打包的 Markdown 文档，再按资源型 handler、`src/actions/` 和惯用目录写/改后端代码
- `database-and-models`：`#[model]`、类型化查询、关系预加载、只进不退的迁移，以及模型/policy/factory 同文件
- `validation-and-input`：类型化请求体校验与查询参数
- `auth-and-authorization`：认证页、`#[policy]`、编译期检查的 `authorize`
- `queues-and-workflows`：任务、队列 job、durable workflow 与事件监听
- `testing-laravel-rust-apps`：测试约定与验收
- `inertia-frontend`：Inertia 前端
- `upgrading-laravel-rust`：v0.2.0 起随 starter kit 提供——升级 `laravel-rust` 依赖、阅读该版本自带的 `upgrade.md`、迁移破坏性变更并跑 clippy 与测试

`writing-laravel-rust-apps` 会通过脚本找到当前依赖版本的文档目录，从 `documentation.md` 或对应指南读 API，而不是靠模型记忆。若你的应用是 v0.2.0 之前生成的、还没有升级技能，作者帖给出了把 `SKILL.md` 下载进 `.agents/skills/upgrading-laravel-rust/` 并写入 `AGENTS.md` 的安装提示。

## Recipe / links
- 应用骨架（技能所在仓）：https://github.com/laravel/rust（2,340★，MIT，默认分支 `0.x`）
- 技能目录：[.agents/skills/](https://github.com/laravel/rust/tree/0.x/.agents/skills)
- 升级技能原文：https://raw.githubusercontent.com/laravel/rust/0.x/.agents/skills/upgrading-laravel-rust/SKILL.md
- 框架实现：https://github.com/laravel/rust-framework（先前记录 197★，MIT）
- 文档：[Developing with AI agents](https://laravel.com/rust/docs/development)
- 发布博文：[Introducing Laravel Rust](https://laravel.com/blog/introducing-laravel-for-rust)
- 技能随 `laravel new` 生成的应用一起出现，一般不用再 `npx skills add`；要单独查看或复用，可直接读骨架仓里的 `SKILL.md`。

## Why it made the cut
官方第一方、场景清楚，8 个 `SKILL.md` 和版本对齐的框架文档都可在公开仓库复核。Taylor Otwell 发布帖互动高，骨架仓已有 2,340★、MIT。这是应用模板里的官方技能，不是第三方教程包。
