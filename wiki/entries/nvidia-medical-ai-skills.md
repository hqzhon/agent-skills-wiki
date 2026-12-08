# NVIDIA Medical AI Skills（NVIDIA MedTech 官方：医学影像技能目录 + 配套验证器）

**Tags:** official, nvidia, medical, medical-imaging, dicom, monai, ct, mri, segmentation, verification, science, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2130285898638197069) · 2026-12-08 20:58（Asia/Shanghai）（英文介绍帖；同作者[中文帖](https://x.com/IntimacyLabX/status/2130285330377134302)与[安装回复](https://x.com/IntimacyLabX/status/2130285945509589377)）
**Engagement:** 英文帖 11 赞 / 9 收藏；仓库 [NVIDIA-Medtech/medical-AI-skills](https://github.com/NVIDIA-Medtech/medical-AI-skills) 169★ / 23 forks，代码 Apache-2.0、文档 / 技能 CC-BY-4.0，12-07 仍有推送。

## When to use
在本地或院内环境处理医学影像数据时：DICOM 预检与 PHI（隐私信息）审计、DICOM 序列转体数据、CT/MR 分割及微调、合成 CT/MR、胸片与数字病理推理、导出 MLflow 证据。仅工程工具目录，不是临床诊断工具。

## What it does
- `skills/` 下 16 个技能，每个封装一个上游工具的文档化入口：`dicom-series-preflight`、`dicom-metadata-extract`、`dicom-series-to-volume`、`nv-segment-ct`、`nv-segment-ctmr`、`nv-generate-ct-rflow`、`nv-generate-mr`、`nv-reason-cxr`、`nv-reason-pathwsi`、`nv-monai-autoresearch`、`medtech-model-evidence-export` 等。
- 针对「静默出错」（解剖方向翻转、HU 窗位 / 缩放错误、stdout 泄漏 PHI、幻觉发现）：`verifiers/` 下有配套验证器，做第二遍领域质量检查，并生成可回放的证据包（含锁定的环境元数据）。
- 每个技能带 `SKILL.md`、`scripts/`、`skill_manifest.yaml`（输入输出、运行时、副作用、验证闸门）和可选 fixtures。
- 本地优先：在自己的数据上运行。

## Recipe / links
- Repo: https://github.com/NVIDIA-Medtech/medical-AI-skills（默认分支 `dev`）
- 快速安装：`npx skills add NVIDIA-Medtech/medical-AI-skills`；单个：`npx skills add NVIDIA-Medtech/medical-AI-skills --skill nv-segment-ct --agent claude-code --yes`
- 完整验证器 / 证据包：克隆整仓，`make list-skills` 建索引，`make verify-skills` 校验；部分生成模型需下载上游权重（如 CT 生成约 5.5 GB）并可能需要 GPU。

## Why it made the cut
NVIDIA MedTech 官方技能目录，169★；每个技能配验证器和证据包，强调可复现与防静默出错，符合科研 / 医疗场景对可验证材料的要求。注意非临床诊断用途。
