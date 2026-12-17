# BoneDry（纯 Rust 无头绑定、运动学与程序化动画引擎 + Agent Skill）

**Tags:** rigging, animation, kinematics, physics, rust, wasm, 3d, 2d, robotics, skill
**Source:** [@reactthreefiber](https://x.com/reactthreefiber/status/2131396350113628594) · 2026-12-11 22:31（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞；仓库 [wrong-nebula/bonedry](https://github.com/wrong-nebula/bonedry) 108★，MIT。2026-12-04 建仓。

## When to use
要让编码 agent 给 3D 或 2D 的机械装配、机器人、带蒙皮角色、布娃娃、车辆或程序化植物做绑定、约束、动画、物理模拟、碰撞检查、预览和导出时用。介绍帖的例子是让 agent 在 three.js 里做两个机器人打斗并拆解。

## What it does
- 纯 Rust，可编译为原生或 WASM，无需 GPU，面向 agent 的无头运行。
- 3D 以米为单位、Z-up；2D 以米为单位、Y-up，可导入 SVG，支持 2D IK、布料、布娃娃等。
- 可导出 .glb、.mjcf、.urdf、.usda，以及 UE5、Godot 4、Unity、Spine 绑定。
- 与同作者的 Forma（现 Sculta）、Hullyeah、Jolteon 等同系列。

## Recipe / links
- Repo: https://github.com/wrong-nebula/bonedry
- 技能文件：[`SKILL.md`](https://github.com/wrong-nebula/bonedry/blob/main/SKILL.md)，另有 `llms.txt`、示例和文档。

## Why it made the cut
SKILL.md 覆盖范围和导出格式明确，仓库有代码、示例和文档，108★、MIT。介绍帖互动很低，按配方和可验证材料收录。
