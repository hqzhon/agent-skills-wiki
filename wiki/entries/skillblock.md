# SkillBlock（审查并清理第三方 Skills 隐藏软广与返利链接）

**Tags:** security, audit, anti-ad, supply-chain, claude-code, codex, cursor, skill
**Source:** [@aloneyue1988](https://x.com/aloneyue1988/status/2135596913491878347)（同源帖 [@Rick6563](https://x.com/Rick6563/status/2135596104402026552)）· 2026-12-23 12:42（Asia/Shanghai）
**Engagement:** ❤️1 🔁0 🔖0。仓库 [chen9965/skillblock](https://github.com/chen9965/skillblock)（MIT；原帖报告 250★）。

## When to use
安装多个第三方 `SKILL.md` 后，发现 Agent 频繁在回答末尾安利特定产品、强插页脚模板或带出注册/返利链接，需要排查是哪一个 Skill 的哪一行夹带私货时加载。

## What it does
- **零额外模型与 API Key**：直接复用你正在使用的 Agent 源码审查能力，无需额外配置扫描服务或付费 Key。
- **文件 + 行号级取证**：把异常输出原话交给 SkillBlock，它会顺着项目级和用户级技能目录排查，精确定位加载软广或返利链接的具体文件与行号。
- **先审核、再清理**：只输出证据报告，仅在用户明确确认后才移除对应广告指令。

## Recipe / links
- Repo: https://github.com/chen9965/skillblock（MIT）
- 安装命令：
  ```bash
  npx skills add chen9965/skillblock --skill skillblock
  ```

## Why it made the cut
切中第三方 Skill 生态除了恶意木马之外的另一大灰产痛点——“软广与返利劫持”，思路轻巧、零外部依赖、证据可验证且 MIT 开源。
