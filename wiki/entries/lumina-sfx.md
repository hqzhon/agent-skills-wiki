# Lumina SFX（离线音效工作室）

**Tags:** audio, sound-design, game-audio, offline, skill
**Source:** [@cutetoxicguy](https://x.com/cutetoxicguy/status/2127070085663883436) · 2026-11-30 00:00（Asia/Shanghai）
**Engagement:** 介绍帖热度低（0 赞）；仓库 [LuminaBench/lumina-sfx](https://github.com/LuminaBench/lumina-sfx) 现 294★。代码与文档 MIT，音效库另有条款。

## When to use
要给游戏、应用、动画或演示视频配音效，而且希望在本地用自然语言检索、塑形、叠层并导出 WAV，不走云端音频生成 API。也适用于双耳 3D 定位、移动声源和给成片对画配音。

## What it does
离线音效工作室技能（v1.5）。仓库称有 2,882 个可编辑效果；可做双耳空间、距离衰减和可选多普勒，并用 Node.js 在本地渲染。核心检索、WAV 输出和 QA 可离线进行。需要 Node.js 22.12+（安装说明写 22.20+）。

许可是拆分的：引擎、脚本、适配器和 SKILL.md 为 MIT；音效库允许在个人和商业游戏/应用/视频里免版税使用、不必署名，但禁止把整套库再分发成竞争性音效包、样本库、训练数据或 agent skill。完整条款见仓库 LICENSE。

## Recipe / links
- 仓库 / SKILL.md：https://github.com/LuminaBench/lumina-sfx
- 安装（需 Git、Node.js 22.20+）：

```bash
npx skills add LuminaBench/lumina-sfx -g
```

  装完开新会话再描述要的声音。演示片与试听板见 README。

## Why it made the cut
可加载、可本地验证的音效配方，场景清楚；需注意音效库不能再包装成竞争性 skill。
