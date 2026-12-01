# /brag（把刚做完的项目做成发布短片）

**Tags:** video, launch, product-demo, hyperframes, skill
**Source:** [@toolkaer](https://x.com/toolkaer/status/2127624961120403925) · 2026-12-01 12:44（Asia/Shanghai）
**Engagement:** 本窗出现在同一条开源盘点里（8 赞 / 5 收藏）；仓库 [latent-spaces/brag](https://github.com/latent-spaces/brag) 现 23,035★ / 1,786 forks，MIT。2026-11-04 扫描曾因当时帖子没给出仓库而跳过，本窗补上。

## When to use
项目刚做完，想很快出一条能分享的发布短片（动效、配乐、分享文案）时用。托管页 [letsbrag.app](https://letsbrag.app) 可以代跑；技能本身免费开源，也可本机安装。经典流程依赖已收录的 [HyperFrames](hyperframes.md)；`/brag-slim` 不绑 HyperFrames，面向较新的模型。

## What it does
两个可加载技能：`brag`（经典 HyperFrames 工作流）和 `brag-slim`（精简版）。在 Opus 5.5 / Sonnet 5.5 / Fable 5.2 上，`/brag` 会自动切到 slim；要经典流程就 `/brag --full`。

## Recipe / links
- Repo: https://github.com/latent-spaces/brag（23,035★，MIT）
- 站点：https://latent-spaces.github.io/brag/ ；代跑：https://letsbrag.app
- Claude Code：

```
/plugin marketplace add latent-spaces/brag
/plugin install brag@brag
```

- Codex：`codex plugin marketplace add latent-spaces/brag`，然后 `codex plugin add brag@brag`
- 其他宿主：

```bash
npx skills add https://github.com/latent-spaces/brag --skill brag
npx skills add https://github.com/latent-spaces/brag --skill brag-slim
```

## Why it made the cut
可加载技能、安装命令和场景都很清楚，仓库星数高。早先缺仓库链接，本窗补齐后收录。须写明：经典版依赖 HyperFrames；站点也提供代跑服务，技能本身仍是 MIT。
