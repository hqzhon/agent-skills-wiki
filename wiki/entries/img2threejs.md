# img2threejs（把参考图重建成可动画的过程式 Three.js 模型）

**Tags:** threejs, 3d, image-to-3d, procedural, animation, skill
**Source:** [@toolkaer](https://x.com/toolkaer/status/2127624961120403925) · 2026-12-01 12:44（Asia/Shanghai）
**Engagement:** 本窗出现在一条开源视频 / 动效盘点里（8 赞 / 5 收藏）；仓库 [img2threejs/img2threejs](https://github.com/img2threejs/img2threejs) 现 22,198★ / 1,885 forks，Apache-2.0。目录此前未收，本窗核对了根目录 SKILL.md。

## When to use
要把参考图里的物体或角色，重建成纯代码、可过质量门、能做动画的 Three.js 模型时用。这是「用代码重建」，不是照片建模、网格抽取或下载素材包。

## What it does
根目录 SKILL.md 当路由，按阶段去读 `grimoire/` / `docs/` 里的细则：从参考图分阶段雕刻，用视觉自检闭环纠偏，再按需导出。支持 Hermes、Claude Code、Codex、OpenCode。官方安装会给检测到的宿主做托管符号链接，以免多份拷贝各自漂移。

## Recipe / links
- Repo: https://github.com/img2threejs/img2threejs（22,198★，Apache-2.0，v2.0.1）
- 演示廊：https://img2threejs.io/
- 安装：

```bash
npx --yes img2threejs@latest install
```

## Why it made the cut
可加载技能、分阶段流程和演示廊都可以核验，仓库星数很高。此前未进目录，本窗盘点帖把仓库带出来后核对收录。与已收 [Three.js Game Skills](threejs-game-skills.md)、[Three.js Awesome Graphics Agent Skills](threejs-awesome-graphics-agent-skills.md) 互补：这条专做「从图重建过程式模型」。
