# finetune-inkling-2-mini（在 Tinker 上微调 Inkling 2 Mini）

**Tags:** finetune, llm, tinker, serving, skill
**Source:** [@migtissera](https://x.com/migtissera/status/2127486213879947518) · 2026-12-01 03:33（Asia/Shanghai）
**Engagement:** 作者发布帖 88 赞 / 1 转发 / 107 收藏；仓库 [drost-ai/finetune-inkling-2-mini](https://github.com/drost-ai/finetune-inkling-2-mini) 现 13★，MIT。本窗新建。与已收录的 [finetune-inkling-2-small](finetune-inkling-2-small.md) 是同一作者、同一套写法，目标模型换成 Inkling 2 Mini（26B-A3B）。

## When to use
要在 [Tinker](https://thinkingmachines.ai/tinker) 上用 LoRA **微调 Thinking Machines 的 Inkling 2 Mini**（约 26.4B 总参数 / 3.4B 独特激活的 looped MoE），并接着在 Tinker 上使用、在笔记本或单卡上本地服务，或发布到 Hugging Face 时用。不要和 Small 那条配方混用——模型、adapter 形状、导出体积和费用都不同。Tinker 训练是付费步骤，技能应在动手花钱前停下来确认。

## What it does
完整的可加载技能，带 `SKILL.md`、Python / Bash 脚本、`requirements.txt` 和一组 `references/` 事实卡。官方写明这套配方跑出过 [Tess-4.5-26B-A3B](https://huggingface.co/migtissera/Tess-4.5-26B-A3B)（训练花费约 $35.17），并给出 SWE-Bench Pro v2 Hard、LongBench v2 等对照数字。导出路径包括：

- 直接在 Tinker 上按原生约 1M 上下文使用
- 在 Mac / 单张 24 GB GPU 上用 `llama.cpp` 合并并转成约 17.6 GB NVFP4 GGUF
- 用 vLLM / SGLang 自托管，或按需发布到 Hugging Face

上游模型权重是 Thinking Machines 的 Apache 2.0；本仓库脚本是 MIT。

## Recipe / links
- Repo：https://github.com/drost-ai/finetune-inkling-2-mini（MIT，13★）
- 把该技能装进 Claude Code / Codex / OpenCode 等支持 `SKILL.md` 的 agent，然后让它按仓库说明微调 Inkling 2 Mini。先读 README 和 `references/`，在付费训练前确认数据、学习率和预算。

## Why it made the cut
与已收的 Small 配方同作者、同结构，但是一条针对 Mini（26B-A3B）的完整新仓库：有 SKILL.md、脚本、环境文件和公开评测对照。介绍帖收藏过百。仓库很新、星数还不高，作为 Small 的并列条目收录。
