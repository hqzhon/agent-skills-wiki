# Laravel Go Skills（官方）

**Tags:** official, laravel, go, backend, skill-pack
**Source:** [@taylorotwell](https://x.com/taylorotwell/status/2128647355293663243) · 2026-12-04 08:27（Asia/Shanghai）
**Engagement:** 作者第一方 v0.2.0 发布帖 271 赞 / 49 收藏 / 9 转 / 16 回复；应用骨架仓 [laravel/go](https://github.com/laravel/go) 现 1,333★ / 49 forks，MIT。2026-11-10 建仓，2026-12-04 仍有推送。与已收的 [Laravel Rust Skills](laravel-rust-skills.md) 是平行的官方 starter-kit 技能包，不是 PHP 的 [Laravel Agent Skills](laravel-agent-skills.md)。

## When to use
新建或迭代 Laravel Go（Laravel for Go，现为 0.x）应用，需要编码 agent 按**本机安装的那一版**框架文档来写路由、模型、校验、授权、队列/工作流、测试或 Inertia 前端，或把应用升级到新的框架版本时用。不要拿 Laravel PHP 或其它 Go web 框架的习惯去猜 API。

## What it does
每个新应用在 `.agents/skills/` 自带 8 个按需加载的官方技能，根目录还有 `AGENTS.md` 与 `CLAUDE.md`：

- `writing-laravel-go-apps`：先定位随框架打包的 Markdown 文档，再按资源型 handler 和惯用目录写/改后端代码
- `database-and-models`：模型、类型化查询、关系、迁移与 factory
- `validation-and-input`：类型化请求体校验与查询参数
- `auth-and-authorization`：认证与授权
- `queues-and-workflows`：任务、队列 job、durable workflow 与事件监听
- `testing-laravel-go-apps`：测试约定与验收
- `inertia-frontend`：Inertia 前端
- `upgrading-laravel-go`：v0.2.0 起随 starter kit 提供——升级依赖、阅读该版本自带的 upgrade guide、迁移破坏性变更并跑测试

`writing-laravel-go-apps` 会去读当前安装版本的文档，而不是靠模型记忆。若你的应用是 v0.2.0 之前生成的、还没有升级技能，作者帖给出了把 `SKILL.md` 下载进 `.agents/skills/upgrading-laravel-go/` 并写入 `AGENTS.md` 的安装提示。

## Recipe / links
- 应用骨架（技能所在仓）：https://github.com/laravel/go（1,333★，MIT，默认分支 `0.x`）
- 技能目录：[.agents/skills/](https://github.com/laravel/go/tree/0.x/.agents/skills)
- 升级技能原文：https://raw.githubusercontent.com/laravel/go/0.x/.agents/skills/upgrading-laravel-go/SKILL.md
- 文档：https://laravel.com/go/docs
- 技能随应用模板一起出现，一般不用再 `npx skills add`；要单独查看或复用，可直接读骨架仓里的 `SKILL.md`。

## Why it made the cut
官方第一方、场景清楚，8 个 `SKILL.md` 和版本对齐的框架文档都可在公开仓库复核。Taylor Otwell 的 v0.2.0 发布帖互动高，骨架仓已有 1,333★、MIT。这是应用模板里的官方技能，不是第三方教程包。
