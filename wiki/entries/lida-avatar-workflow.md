# Lida 3D 角色制作流程（AI 生成网格 → Blender 精修 → VRM 导出）

**Tags:** 3d, character, blender, vrm, avatar, rigging, tripo, japanese, skill
**Source:** [@cutetoxicguy](https://x.com/cutetoxicguy/status/2129999391662714880) · 2026-12-08 02:00（Asia/Shanghai）
**Engagement:** 源帖互动很少；仓库 [Lida-V/3DCharaMakeSkills-Lida](https://github.com/Lida-V/3DCharaMakeSkills-Lida) 99★，v1.16.0，Lida Attribution License 1.0（资料 / 代码可用，公开应用或新 skill 需署名；同梱参照模型禁止再分发）。

## When to use
用 Tripo 等 AI 3D 生成服务拿到基础网格后，要在 Blender 里修手指塌陷、头发穿模、眼睛扁平、表情、服装和配件，最后导出 VRM 角色时用。

## What it does
- 一个技能 `skills/lida-avatar-workflow`，45 章指南 + 44 套图解，日文 / 英文。
- 手部：指关节、骨骼 roll、权重，以及握拳时该检查什么；面部：重建扁平眼睛、口型、中间值表情检查。
- 另有头发、服装、配件、翅膀、次级运动章节；身体和头分开生成时的比例与接缝检查。
- 18 个辅助脚本输出 JSON：检测肘膝拉伸边、头发穿透衣服、VRM 导出是否含预期表情和材质；仍要求人工目视复核。
- 发布包附两个完成的 VRM 1.0 角色和一个带面部绑定的 Blender 文件。

## Recipe / links
- Repo: https://github.com/Lida-V/3DCharaMakeSkills-Lida
- 安装：把 `skills/lida-avatar-workflow` 整目录（含参考文档、图片、LICENSE、NOTICE、脚本）复制到 agent 的技能目录，不要只拷 SKILL.md。
- Tripo 新生成顺序：Smartmesh P2.0（T-pose）→ Smart UV → 2K 贴图。

## Why it made the cut
针对「AI 生成网格后期精修」这一具体环节，章节、检查脚本和参照模型都可验证；许可有署名要求，收录时注明。
