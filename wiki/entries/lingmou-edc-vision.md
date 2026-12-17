# 灵眸 Lingmou（全国大学生电子设计竞赛视觉任务 Codex Skill：多通道 OpenCV/cv_lite 与串口控制）

**Tags:** cv, opencv, embedded, competition, robotics, codex, zh, skill
**Source:** [@fan1769311](https://x.com/fan1769311/status/2133542165167190227) · 2026-12-17 20:37（Asia/Shanghai）
**Engagement:** 源帖刚发布。仓库 [Loclove/Electronics-Design-Competition-Skill](https://github.com/Loclove/Electronics-Design-Competition-Skill)。

## When to use
备战电子设计竞赛或嵌入式视觉项目（自动瞄准、黑白/颜色目标识别、高帧率 OpenCV / `cv_lite` 与下位机串口联调），希望按赛题要求分层搭建工程链路时。

## What it does
- 将「赛题理解 → 硬件适配 → 视觉识别 → 高帧率优化 → 串口控制 → 现场调参」串成固定工程流程
- 默认采用多通道架构：低分辨率识别保 FPS + ROI 验证 + 高分辨率显示/坐标映射 + 串口协议输出
- 支持从零搭建 OpenCV / `cv_lite` 框架，或在官方固件例程与已有脚本上叠加优化；推荐通过 `Use $lingmou` 手动唤醒

## Recipe / links
- 仓库：https://github.com/Loclove/Electronics-Design-Competition-Skill

## Why it made the cut
满足 ①②③：中文硬核竞赛视觉工程技能，结构清晰、原则明确，公开仓库与 `SKILL.md` 可验证。
