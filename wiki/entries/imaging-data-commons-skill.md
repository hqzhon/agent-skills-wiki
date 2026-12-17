# Imaging Data Commons Skill（NCI 公开癌症影像数据的检索与下载）

**Tags:** medical-imaging, cancer, dicom, radiology, research, data, official, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2132417816124858547) · 2026-12-14 18:10（Asia/Shanghai）
**Engagement:** 介绍帖 16 赞 / 12 收藏；仓库 [ImagingDataCommons/imaging-data-commons-skill](https://github.com/ImagingDataCommons/imaging-data-commons-skill) 46★，MIT。

## When to use
做影像组学、医学图像分割或肿瘤相关研究，需要从美国国家癌症研究所（NCI）的 Imaging Data Commons 找公开 CT / MR / PET 数据并准备下载时用。

## What it does
- 按癌症类型、影像模态或解剖部位找数据集，查带专家分割标注的影像，构建研究队列。
- 查数据许可、生成引用、追溯数据来源，给出浏览器 DICOM 预览链接。
- 生成下载命令：用 `idc-index` Python 包，或直接从公开 S3/GCS 桶传输。
- 元数据查询走托管的 IDC MCP 或 REST API，不需认证；需要 Python 3.10+ 和网络。

## Recipe / links
- Repo: https://github.com/ImagingDataCommons/imaging-data-commons-skill
- 技能文件：[`SKILL.md`](https://github.com/ImagingDataCommons/imaging-data-commons-skill/blob/main/SKILL.md)
- 安装：`npx skills add ImagingDataCommons/imaging-data-commons-skill`；其他环境见 [USAGE.md](https://github.com/ImagingDataCommons/imaging-data-commons-skill/blob/main/USAGE.md)

## Why it made the cut
官方组织维护的科研数据技能，能力和依赖边界写得清楚，MIT。
