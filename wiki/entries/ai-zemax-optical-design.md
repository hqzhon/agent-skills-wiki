# AI Zemax Optical Design（经 ZOS-API 驱动 OpticStudio 做光学设计）

**Tags:** optics, zemax, lens-design, engineering, windows, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2129036558275948999) · 2026-12-05 10:14（Asia/Shanghai）
**Engagement:** 第三方介绍 8 赞 / 2 转 / 4 回复 / 1 收藏；仓库 [Jerry-del975/ai-zemax-optical-design](https://github.com/Jerry-del975/ai-zemax-optical-design) 现 102★ / 17 forks，MIT。2026-06 建仓，2026-12-04 仍有推送（v1.3.0）。

## When to use
要让编码 agent **直接操作**本机上的 Ansys Zemax OpticStudio（经 ZOS-API / ZOSPy），把光学需求或已有 `.zmx` / `.zos` / `.zar` 做成可执行的多阶段设计循环时用。适合已经有 OpticStudio 许可证、想自动建镜头、写评价函数、分阶段优化并导出 MTF / 点列图等分析的光学工程师。

不要用它代替无许可证的开源分析：只读 `.zmx`、用 Optiland / RayOptics 交叉验证，请看已收录的 [Optics Agent Skills](optics-agent-skills.md)。本技能需要 **Windows 10/11** 和 OpticStudio v20.3+。

## What it does
根目录 [`SKILL.md`](https://github.com/Jerry-del975/ai-zemax-optical-design/blob/master/SKILL.md) 把交付物钉死为：归一化需求 JSON、可运行的 ZOS-API 脚本、优化前基线分析、分阶段变量/约束/评价函数计划、各阶段版本化镜头文件，以及带指标与未解风险的设计日志。默认流程是可行性 → 像质 → 视场平衡 → 可制造性；有更接近的官方/目录种子时不得凭空发明起始结构。

仓库还提供定焦与变焦设计脚本、APS-C 18–55mm F/1.4 变焦示例（v1.3.0 改为 JSON profile 驱动）、ZOSPy 连接层（Interactive Extension 或 Standalone）以及 pythonnet 回退脚本。

## Recipe / links
- Repo: https://github.com/Jerry-del975/ai-zemax-optical-design（102★，MIT）
- 技能：https://github.com/Jerry-del975/ai-zemax-optical-design/blob/master/SKILL.md
- 安装（需本机 OpticStudio）：
  ```bash
  git clone https://github.com/Jerry-del975/ai-zemax-optical-design.git
  cd ai-zemax-optical-design
  pip install zospy pythonnet
  npm install                  # 默认装到 ~/.claude/skills/ai-zemax-optical-design/
  # npm run install:codex      # 或装到 ${CODEX_HOME:-~/.codex}/skills/
  ```
  装完请重启对应 agent。

## Why it made the cut
与已收的 Optics Agent Skills（开源引擎只读分析）互补：这条是对着真实 OpticStudio 做设计循环的可安装技能，有完整 `SKILL.md`、脚本、schema 和示例处方。第三方介绍帖和 102★ 仓库都能核对；运行前必须自备 Windows 与商业许可证。
