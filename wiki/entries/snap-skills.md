# Stanford SNAP Skills（斯坦福 SNAP 实验室 Claude Code 插件技能集：引用核查、论文写作与演示文稿）

**Tags:** research, academic, stanford, citations, presentation, claude-code, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2133789357546799173) · 2026-12-18 13:00（Asia/Shanghai）
**Engagement:** ❤️1 🔁0 🔖0。仓库 [snap-stanford/snap-skills](https://github.com/snap-stanford/snap-skills)。

## When to use
科研与学术工程团队在 Claude Code / Codex 中做参考文献真实性核查（Crossref / OpenAlex / PubMed）、论文写作、学术演示文稿生成，或参考顶级实验室如何用 Claude Code 插件沉淀内部集群与工作流规范。

## What it does
- 由斯坦福 Jure Leskovec SNAP 研究组维护的 Agent Skills 仓库，包含通用的科研技能（如 `reference-checking`、`create-presentation`、`paper-writing`）以及面向 SNAP/ILC 集群的 SLURM 作业等实验室基础设施技能
- 打包为标准 Claude Code 单插件市场，安装后按 `snap-skills:` 命名空间调用或由模型按任务描述自动触发

## Recipe / links
- 仓库：https://github.com/snap-stanford/snap-skills
- 单独安装某个 Skill（如 `reference-checking` 或 `create-presentation`）：直接复制仓库中对应技能目录（含 `SKILL.md`）到宿主 skills 目录
- 整包插件安装：详见仓库 README 的 Claude Code marketplace 指令

## Why it made the cut
满足 ①②③：高校顶级研究组真实在用的科研技能包，通用学术技能（引用核查/做 PPT/论文写作）可直接抽出来复用。
