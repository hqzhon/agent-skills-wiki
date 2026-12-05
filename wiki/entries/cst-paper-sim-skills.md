# CST Paper Simulation Skills（论文复现到 CST 电磁仿真）

**Tags:** science, electromagnetics, cst, research, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2128887248888500265) · 2026-12-05 00:20（Asia/Shanghai）
**Engagement:** 介绍帖 8 赞 / 5 收藏；仓库 [Neil2DP/cst-paper-sim-skills](https://github.com/Neil2DP/cst-paper-sim-skills) 现 16★，MIT。流程在 CST Studio Suite 2025 真机实测。

## When to use
要从电磁论文提取几何、材料和仿真参数，做公式检查，再在 **CST Studio Suite 2025** 里建模、求解并汇报 S 参数/方向图等结果，或做三方验证和创新点提炼时用。必须使用 CST 自带 Python（3.8–3.12）；系统 Python 3.13+ 不可用。其他 CST 版本未验证。

## What it does
10 个通用 Agent Skills（每个文件夹一份 `SKILL.md`），覆盖读论文 → 提参数 → 公式扫雷 → CST 建模仿真 → 结果汇报 → 三方验证 → 创新提炼：

`em-simulation-pipeline`（总编排）、`paper-parser`、`paper-formula-falsify`、`cst-modeling-guide`、`cst-automation`、`cst-em-sim`、`cst-result-report`、`em-verification`、`em-innovation`，以及可选的 `vision`。

`cst-em-sim/SKILL.md` 里有 17 条 CST 2025 实测坑（例如网格命令经 COM 静默失效、中文路径会加载失败、1D 结果必须逐条导出）。可选远程把求解委托给局域网另一台装 CST 的 Windows 机器。

## Recipe / links
- Repo: https://github.com/Neil2DP/cst-paper-sim-skills（16★，MIT）
- 安装：克隆仓库，把 `skills/` 下 10 个文件夹拷进 agent 的 skills 目录（如 `~/.claude/skills/` 或 `~/.zcode/skills/`），重启会话。
- 建议设置 `CST_INSTALLPATH_2025`，并在每个仿真项目根目录准备 `cst_config.py`（见 `cst-automation` 技能）。路径占位符要换成自己的实际路径，且工程路径需为 ASCII。

## Why it made the cut
这是带实测坑清单的 10 技能科研包，场景从读论文到 CST 求解完整可执行，不是空泛的「帮我做电磁仿真」。需要本机 CST 2025 许可。
