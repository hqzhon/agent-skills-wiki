# cover-skill（本地渲染中文排版封面的 Agent Skill）

**Tags:** design, chinese, typography, cover, xiaohongshu, douyin, bilibili, wechat, mit, skill
**Source:** [@ningyang86](https://x.com/ningyang86/status/2135638487604892159) · 2026-12-23 15:27（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [Alicmer/cover-skill](https://github.com/Alicmer/cover-skill)（MIT）。

## When to use
运营小红书、抖音、B站或微信公众号，需要批量制作高清晰度中文排版封面，且想彻底规避文生图模型常见的汉字崩坏、乱码以及付费生图 API 成本时使用。

## What it does
- **多平台比例覆盖**：原生支持小红书 3:4、抖音 9:16、B站横版与微信公众号头图等中文内容平台常用画幅。
- **26 套排版模板 + 批量导出**：支持套用内置中文排版模板、叠加可选照片背景，并一键批量渲染导出。
- **纯本地渲染、零 API 费用**：在本地完成字体排版与导出，保证每个汉字笔画准确无误。

## Recipe / links
- Repo: https://github.com/Alicmer/cover-skill（MIT）
- 安装：
  ```bash
  npx skills add Alicmer/cover-skill
  ```

## Why it made the cut
精准解决中文自媒体内容流水线中“AI 生图汉字易错 + 付费 API 慢贵”的核心痛点，MIT 开源且直接覆盖国内四大主流平台画幅。
