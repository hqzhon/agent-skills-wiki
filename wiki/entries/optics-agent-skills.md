# Optics Agent Skills（光学设计：多引擎交叉验证）

**Tags:** optics, lens-design, engineering, zemax, skill-pack
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2127968022799483076) · 2026-12-02 11:28（Asia/Shanghai）
**Engagement:** 第三方介绍 18 赞 / 3 转 / 5 回复 / 7 收藏；安装说明在[跟帖](https://x.com/CommunismHaruh1/status/2127968054386811256) · [laweit-lxy/optics-agent-skills](https://github.com/laweit-lxy/optics-agent-skills) · MIT · 3★

## When to use
要让编码 agent 分析 Zemax `.zmx` 镜头处方、做光线追迹和像质评估，并用第二套开源引擎独立复核数字的时候。适合光学工程、光电和精密仪器工作流。

## What it does
多技能包，引擎版本钉死，镜头文件默认只读。核心包括：`design-optical-systems`（Optiland：EFL、F 数、spot / OPD、FFT PSF/MTF，并带 Cooke 检查和 Hubble 等参考）；`cross-check-optical-designs`（RayOptics 独立重算，给出 PASS / INSPECTED / MISMATCH / FAIL）；`diagnose-optical-discrepancies`（逐面对比并追查玻璃目录、物距等差异）。另外还有光谱波长标定、光机结构与 STEP 导出等技能。带 CI、测试数据和 MCP / CLI。

## Recipe / links
- Repo: https://github.com/laweit-lxy/optics-agent-skills （MIT，3★，有 CI；需 Python 3.12）
- Claude Code：`/plugin marketplace add laweit-lxy/optics-agent-skills`，再 `/plugin install optics-agent-skills@optics-agent-skills`
- Codex：把 `skills/` 下各目录拷或链到 `~/.codex/skills/`；诊断技能还需要仓库里的 `src/`，建议从完整克隆链接
- 每个技能建议单独 venv（引擎钉的 NumPy 版本不同），见仓库 README 的 Install 段
- 入口：[skills/](https://github.com/laweit-lxy/optics-agent-skills/tree/main/skills) · [README](https://github.com/laweit-lxy/optics-agent-skills)

## Why it made the cut
不是口号式「AI 做镜头」，而是可安装技能 + 钉死的开源引擎 + 交叉验证和诊断，还有 CI。星数不高，但仓库和介绍帖都能核对。OpticStudio / Zemax 商业功能仍要自备许可；开源路径走 Optiland / RayOptics。
