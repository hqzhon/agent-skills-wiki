# Laravel Rust Skills（官方）

**Tags:** official, laravel, rust, backend, skill-pack
**Source:** [@taylorotwell](https://x.com/taylorotwell/status/2127837916684800372) · 2026-12-02 02:51（Asia/Shanghai）
**Engagement:** 作者第一方介绍帖 230 赞 / 23 收藏 / 16 转 / 14 回复；应用骨架仓 [laravel/rust](https://github.com/laravel/rust) 现 545★ / 22 forks，MIT。同组织框架实现仓 [laravel/rust-framework](https://github.com/laravel/rust-framework) 现 197★，MIT。2026-10-05 建仓，2026-12-01 仍有推送。

## When to use
新建或迭代 Laravel Rust（Laravel for Rust，现为 0.x beta）应用，需要编码 agent 按**本机安装的那一版**框架文档来写路由、模型、校验、授权、队列/工作流、测试或 Inertia 前端时用。不要拿 Laravel PHP 或其它 Rust web 框架的习惯去猜 API。

## What it does
每个新应用在 `.agents/skills/` 自带 7 个按需加载的官方技能，根目录还有 `AGENTS.md` 与导入它的 `CLAUDE.md`：

- `writing-laravel-rust-apps`：先定位随框架打包的 Markdown 文档，再按资源型 handler、`src/actions/` 和惯用目录写/改后端代码
- `database-and-models`：`#[model]`、类型化查询、关系预加载、只进不退的迁移，以及模型/policy/factory 同文件
- `validation-and-input`：类型化请求体校验与查询参数
- `auth-and-authorization`：认证页、`#[policy]`、编译期检查的 `authorize`
- `queues-and-workflows`：任务、队列 job、durable workflow 与事件监听
- `testing-laravel-rust-apps`：测试约定与验收
- `inertia-frontend`：Inertia 前端

`writing-laravel-rust-apps` 会通过脚本找到当前依赖版本的文档目录，从 `documentation.md` 或对应指南读 API，而不是靠模型记忆。

## Recipe / links
- 应用骨架（技能所在仓）：https://github.com/laravel/rust（545★，MIT，默认分支 `0.x`）
- 技能目录：[.agents/skills/](https://github.com/laravel/rust/tree/0.x/.agents/skills)
- 框架实现：https://github.com/laravel/rust-framework（197★，MIT）
- 文档：[Developing with AI agents](https://laravel.com/rust/docs/development)
- 发布博文：[Introducing Laravel Rust](https://laravel.com/blog/introducing-laravel-for-rust)
- 技能随 `laravel new` 生成的应用一起出现，一般不用再 `npx skills add`；要单独查看或复用，可直接读骨架仓里的 `SKILL.md`。

## Why it made the cut
官方第一方、场景清楚，7 个 `SKILL.md` 和版本对齐的框架文档都可在公开仓库复核。Taylor Otwell 发布帖互动高，骨架仓已有 545★、MIT。这是应用模板里的官方技能，不是第三方教程包。
