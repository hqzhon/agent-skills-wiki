# HireReady（求职全流程 Agent Skill：同岗对标体检、事实驱动改 Word 简历与人工确认投递）

**Tags:** career, resume, job-search, docx, benchmark, human-in-the-loop, mit, skill
**Source:** [@fngly343149](https://x.com/fngly343149/status/2136262983013822653) · 2026-12-25 08:49（Asia/Shanghai）
**Engagement:** 仓库 [Charliecl-Lau/HireReady](https://github.com/Charliecl-Lau/HireReady)（MIT）。

## When to use
求职改简历不知道竞争力排位、想基于已确认事实产出可编辑 Word 简历，或希望 Agent 预先填好投递表单但把最终点击发送留给自己时使用。

## What it does
- **Resume Benchmark（对标体检）**：把你的简历与同岗位样本做横向对标，附 ATS 解析检查与逐条 bullet 点评。
- **Resume Rewrite（事实驱动改写）**：只依据用户确认过的真实经历改写，输出可直接编辑的 Word 简历或在聊天中打磨单条 bullet。
- **Auto Apply（人工把关投递）**：准备私密申请材料并在支持的表单上预填字段，但强制由用户本人点击提交；支持英文、简体中文与繁體中文。

## Recipe / links
- Repo: https://github.com/Charliecl-Lau/HireReady
- Playbook: https://github.com/Charliecl-Lau/HireReady/blob/HEAD/skills/benchmark-resume/playbook.md
- Install: 按仓库 README 将技能发送给 Claude Code / Codex 等 Agent 安装

## Why it made the cut
把求职拆成可独立调用的「对标→改写→备投」三件套，严守不编造经历与人类最终提交的边界，中英文开箱可用。
