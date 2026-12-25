# RuiC Card Skill（3D 全息闪卡通用 Agent Skill）

**Tags:** 3d, blender, threejs, creative, holographic, card, multimodal, zh, skill
**Source:** [@GemengX](https://x.com/GemengX/status/2134927184733098255) · 2026-12-21 16:21（Asia/Shanghai）
**Engagement:** ❤️7 🔁0 🔖1。仓库 [HRuiCcc/RuiC-card-skill](https://github.com/HRuiCcc/RuiC-card-skill)（748★ / 61 forks）。

## When to use
想把一句话描述或一张参考图自动做成「浏览器可拖转、带视差景深与视角流光」的 3D 全息收藏卡网页，同时拿到可继续精修的 Blender 工程文件时加载。

## What it does
宿主无关（不挑 Agent，只要能调用多模态模型与本地 Python 即可），串起 5 步全自动闪卡生产线：
1. **同坐标画四层图**：主体、背景、线稿、文字分层绘制，保证对齐。
2. **Blender 自动搭 3D 场景**：自动下载项目局部便携版 Blender（不污染系统环境），将四层图按景深拉开（主体前凸、背景后缩）。
3. **全息材质**：支持镭射彩虹（相位随视角流动）与烫金 / 银箔 / 珠光 / 原画四种质感。
4. **单文件 Three.js 网页 + 实测**：按同套 UV 公式重建材质，起本地服务并用浏览器验证拖拽、翻面、滑块与手机布局。
5. **完整交付**：网页 + `card.blend` + 四层透明 PNG + `card-config.json` + 渲染图。

## Recipe / links
- 仓库：https://github.com/HRuiCcc/RuiC-card-skill
- 根技能文件：`SKILL.md`（11KB，附中/英文 README）
- 安装：clone 仓库并将技能目录加入 Agent skills 路径，直接输入角色描述或参考图即可触发全流程。

## Why included
748★ 高社区信号，把多模态分层出图、便携 Blender 自动化与 Three.js 浏览器自检打通成一条「一句话出成品」的创意流水线。
