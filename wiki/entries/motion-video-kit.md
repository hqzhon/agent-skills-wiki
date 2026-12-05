# Motion Video Kit（商业宣传片：独立评审循环 + 动效 / 声音规则）

**Tags:** video, motion-design, marketing, threejs, claude-code, skill
**Source:** [@cyan02946497642](https://x.com/cyan02946497642/status/2129198410230104132) · 2026-12-05 20:57（Asia/Shanghai）
**Engagement:** 本窗中文介绍帖互动很少（1 赞）；仓库 [echris6/motion-video-kit](https://github.com/echris6/motion-video-kit) 现 1,498★，MIT。最近推送 2026-10-14。

## When to use
要用 Claude Code（或把 SKILL.md 当上下文给其他模型）给真实企业做发布片风格的宣传片、样片或讲解视频，或评审一条已做好的片子时用。脚本需要 `ffmpeg` / `ffprobe`（带 `ebur128` 滤镜）；渲染推荐 HyperFrames，但规则本身不绑渲染器。

## What it does
技能 `business-motion-film` 把拆解 28 条 SaaS 发布片和三条样片多轮评审的经验写成可检查的规则：
- **Gauntlet 评审循环**：制作者与评判者分开，新评审对着实际成片逐项核对并记账，附现成评审提示词
- **运动语法**：6 条规则 + 16 种可复用机制，28 条参考片只给链接与笔记
- **质量门槛**：冻帧、响度、对比度、品牌色等可测检查
- **声音**：按成片结尾倒排配乐、小动作配音效、混音目标
- **商业手册、Three.js 产品镜头模式、真实设备动作匹配**
- **脚本与模板**：冻帧 / 响度测量、联系表、音效柔化、组件实验室

## Recipe / links
- Repo: https://github.com/echris6/motion-video-kit（1,498★，MIT）
- 安装（Claude Code）：
  ```sh
  git clone https://github.com/echris6/motion-video-kit.git
  cp -r motion-video-kit/business-motion-film ~/.claude/skills/
  # 或单项目：cp -r motion-video-kit/business-motion-film <project>/.claude/skills/
  ```
- 然后直接要一条商业宣传片 / 样片 / 讲解视频，或要求评审已有成片。其他模型：贴入 `business-motion-film/SKILL.md` 和所需 references。

## Why it made the cut
有清晰 SKILL.md、可测质量门槛和配套脚本，仓库星标高、可核对。与已收的 [Motion Design Skills](motion-design-skills.md)、[OpenMotion](openmotion.md) 侧重点不同：这里偏「给客户交付的商业片」和评审流程。介绍帖本身信号弱，收录依据主要是仓库。
