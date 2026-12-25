# 漫剧老李 · AIGC 短剧 / 漫剧全流程 Skill（V8.2.0-SLIM）

**Tags:** video, short-drama, aigc, storyboard, seedance, workflow, qc, zh, openclaw, skill
**Source:** [@joshesye](https://x.com/joshesye/status/2135213188975141358) · 2026-12-22 11:17（Asia/Shanghai）
**Engagement:** ❤️2 🔁0 🔖1。仓库 [lixiaoxiao9888-create/manju-laoli-skill](https://github.com/lixiaoxiao9888-create/manju-laoli-skill)（~4,000★ / 506 forks，MIT）。

## When to use
制作 AIGC 连续短剧、漫剧或电影感短片，需要把「一句话需求」按工业化流程拆成可直接投喂给视频模型（如 Seedance 2.5 / 2.0）的剧本、资产、分镜与七段式提示词，并希望用硬性机检把关交付质量时加载。

## What it does
- **四层纵深架构（1 总控 + 10 子技能 + 53 份规则库）**：覆盖「① 立项锁（五道锁 + I 画风锁）→ ② 剧本（六阶段门控 + 圆桌）→ ③ 资产（先锁后拍、场景五宫格）→ ④ 分镜（文武三轨、三大打戏引擎、站位方案 C+/C++）→ ⑤ 投喂（七段式 + 接线单）→ ⑥ 质检」完整链路。
- **脚本化自动质检闸门**：内置 `check_package.py` 包级静态检查与语义回归，以及 `C1~C41 + G1~G8` 出稿机检，要求 FAIL 清零才交付。
- **多宿主与多平台适配**：MIT 开源（175 个文件），支持 OpenClaw 同级部署，并兼容 Coze、Dify、WorkBuddy 及主流 Agent 环境。

## Recipe / links
- Repo: https://github.com/lixiaoxiao9888-create/manju-laoli-skill（~4,000★ / 506 forks，MIT）
- 安装与自检（OpenClaw 示例）：
  ```bash
  openclaw skills install ./short-drama-director --as short-drama-director
  python3 short-drama-director/scripts/check_package.py
  ```

## Why it made the cut
约 4,000★ / 506 forks 的高热中文 AIGC 短剧工业化技能套件，把立项锁定、三轨分镜与 C1~C41 自动化质检脚本全部开源沉淀为可复用规范。
