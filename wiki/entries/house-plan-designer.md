# 户型图设计器 Skill（house-plan-designer：一张户型图 → 可交互的装修设计器网页）

**Tags:** design, interior-design, architecture, floor-plan, cad, dxf, 3d, html, chinese, skill
**Source:** [@CryptoOracle666](https://x.com/CryptoOracle666/status/2130467898103611628) · 2026-12-09 09:01（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞 / 0 收藏（帖中称「今日 +82 ★」）；仓库 [ZWD11/house-plan-designer](https://github.com/ZWD11/house-plan-designer) 1,106★ / 187 forks，MIT，最近推送 2026-11-13。

## When to use
手上有一张户型图（房产 / 家装平台户型图、售楼处户型图、手绘带尺寸平面图）或 CAD 图纸（矢量 PDF、DXF、原始结构图、黑底 CAD 截图），想让 agent 把它还原成一个双击就能打开的单文件 HTML 装修设计器：2D 布置、3D 鸟瞰 / 漫游、家具摆放、水电 / 吊顶 / 铺装 / 拆改图层、报价和施工图。装修前想先自己看看家具怎么摆、管线怎么走时用。

## What it does
- 根目录 `SKILL.md` 规定：agent 不改模板 `assets/template.html`，只负责写出准确的 **HouseSpec（户型描述 JSON）**，格式见 `reference/spec-format.md`（动手前必读）。
- `scripts/` 下三十多个脚本负责读图、量墙、识别尺寸数字、透视校正、CAD 矢量解析、两张图对位，以及交付前的墙体 / 尺寸链 / 家具摆放 / 水电逐房间审计（如 `wallaudit.py`、`dxfaudit.py`、`elecaudit.mjs`、`qa.mjs`）。
- 产出的设计器：2D 布置、3D 漫游、定制家具、水电 / 吊顶 / 铺装 / 拆改、算量报价、施工图，可导出 DXF；电路、水管、网线、冷热水、排水自动排布。
- 黑底 CAD 截图自动找轴网定比例；Windows / macOS / Linux / 云端容器（含无显卡）可跑。

## Recipe / links
- Repo: https://github.com/ZWD11/house-plan-designer
- 安装（README）：`git clone https://github.com/ZWD11/house-plan-designer ~/.claude/skills/house-plan-designer`
- 依赖：`pip install numpy pillow opencv-python pymupdf ezdxf pypdf`（另有 scipy 用于透视拟合），`cd scripts && npm install`（只装 puppeteer-core，浏览器由脚本自动查找系统 Chrome / Edge / Chromium）
- 仓库 README 注明：要想达到满血效果，不推荐使用诸如豆包等大模型。

## Why it made the cut
根目录 SKILL.md 写清触发词和「只写 HouseSpec、不改模板」的分工，配套脚本覆盖读图、建模和交付前对账；仓库 1,106★、MIT，有输入 / 输出示例图。场景明确（户型图 → 装修设计器），与已收录的 Architectural Concept Design（任务书 → 概念方案 DXF/PDF）互补。介绍帖本身无互动，收录依据是仓库。
