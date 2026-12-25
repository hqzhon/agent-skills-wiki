# MHub Segmentation Skill（MHub.ai 官方医学影像分割模型检索与工作流 Skill）

**Tags:** official, medical-imaging, healthcare, segmentation, nifti, dicom, snomed, claude-code, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2135895736642658676) · 2026-12-24 08:30（Asia/Shanghai）
**Engagement:** ❤️5 🔖1 🔁1。仓库 [MHubAI/MHubSkill](https://github.com/MHubAI/MHubSkill)。

## When to use
医学影像科研或工程场景下，需要按模态（CT / MR / PET）和解剖部位检索 MHub.ai 分割模型、查询 SNOMED CT 解剖编码，或生成 NIfTI/NRRD 推理 YAML 与 DICOM-SEG 转换配置时使用。

## What it does
- **模型检索（Model Discovery）**：按成像模态、器官解剖结构（肝、肺、心脏等）或任务能力查询适用的 MHub 模型（如 TotalSegmentator）。
- **解剖编码查询（Segment Lookup）**：离线内置 155 个解剖结构的 SNOMED CT 编码、显示配色与元数据。
- **工作流与 DICOM-SEG 配置生成**：自动生成在 NIfTI/NRRD 上运行 MHub 模型的 YAML 工作流，以及用于 DICOM-SEG 转换的 DCMQI 元数据 JSON；支持离线优先并可通过 Python 辅助脚本按需刷新模型缓存。

## Recipe / links
- Repo: https://github.com/MHubAI/MHubSkill
- SKILL.md: https://github.com/MHubAI/MHubSkill/blob/main/SKILL.md
- Install (Claude Code): 复制技能目录至 `~/.claude/skills/` 或 `.claude/skills/`，可直接 `/mhub-segmentation` 调用；Claude.ai 支持打包 ZIP 在 Settings → Features → Skills 上传。

## Why it made the cut
医学影像开源模型平台 MHub.ai 官方出品，离线内置 155 项 SNOMED CT 解剖编码与辅助脚本，把专业医学影像模型选型和配置生成封装成了可直接落地的垂直领域 Skill。
