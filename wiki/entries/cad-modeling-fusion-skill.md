# CAD Modeling Fusion Skill（自然语言生成 Fusion / FreeCAD / OpenSCAD 模型）

**Tags:** cad, fusion, freecad, openscad, 3d, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2129112875893444744) · 2026-12-05 15:17（Asia/Shanghai）
**Engagement:** 第三方介绍 9 赞 / 2 转 / 4 收藏；仓库 [Foster1202/cad-modeling-fusion-skill](https://github.com/Foster1202/cad-modeling-fusion-skill) 现 2★，MIT。2026-06 建仓，仓最近推送停在 2026-07-21。

## When to use
要把自然语言工程需求变成可校验的参数化 CAD 规格，并生成 Autodesk Fusion、FreeCAD 或 OpenSCAD 脚本时用。适合已经（或准备）在本机安装其中一种后端、需要 STEP / STL / OBJ 导出的机械件或简单 CSG 模型。

生成的脚本执行前必须人工审查。没有后端软件时，仍可先做 `ModelSpec` 校验，但不能真正出模型。

## What it does
根目录 [`SKILL.md`](https://github.com/Foster1202/cad-modeling-fusion-skill/blob/main/SKILL.md) 把流程钉在：写 `ModelSpec` JSON → `scripts/validate_spec.py` 校验 → `scripts/generate_model.py` 按 backend 出脚本。支持 Fusion Python、FreeCAD Python 和 OpenSCAD 源码，并带示例规格（如手机支架、试管架）。可选给出在 Fusion 里跑脚本的 Computer Use 计划。

核心工具只用 Python 3.10+ 标准库；要真正建模才需要对应 CAD 软件。

## Recipe / links
- Repo: https://github.com/Foster1202/cad-modeling-fusion-skill（2★，MIT）
- 技能：https://github.com/Foster1202/cad-modeling-fusion-skill/blob/main/SKILL.md
- 安装：把仓库（保持 `SKILL.md`、`scripts/`、`references/`、`assets/` 在一起）拷到或链到 agent 的 skills 目录，例如 Codex 的 `$CODEX_HOME/skills/cad-modeling-fusion/`，或 Claude Code / Cursor 的对应技能目录。
  ```bash
  git clone https://github.com/Foster1202/cad-modeling-fusion-skill.git
  python scripts/validate_spec.py assets/examples/phone_stand/example.spec.json
  python scripts/generate_model.py --spec assets/examples/phone_stand/example.spec.json --backend fusion --out outputs/phone_stand/fusion
  ```

## Why it made the cut
有完整规格、校验/生成脚本和三种后端路径，和已收的 design:os 3D Blender、Bambu Studio AI、OmniSolidWorks 不是同一包。第三方介绍帖可核对；星标很少，且仓库自 2026-07-21 后再无推送，使用前先看脚本是否仍适配你的 Fusion / FreeCAD 版本。
