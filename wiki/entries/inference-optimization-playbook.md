# Inference Optimization Playbook（本地 MoE 大模型推理提速手册）

**Tags:** local-llm, inference, moe, offload, multi-gpu, llama-cpp, vllm, benchmark, performance, skill
**Source:** [@superalesha](https://x.com/superalesha/status/2130255494497329484) · 2026-12-08 18:57（Asia/Shanghai）（作者本人发布，仓库链接在[同串回帖](https://x.com/superalesha/status/2130255532376068167)）
**Engagement:** 源帖 40 赞 / 36 收藏；仓库 [alesha-pro/inference-optimization-playbook](https://github.com/alesha-pro/inference-optimization-playbook) 163★，MIT，12-07 仍有推送。

## When to use
想让本地 LLM 推理更快、或解释为什么慢时用，尤其是显存放不下的大 MoE 模型：专家卸载到内存、热专家放置、专家缓存、CPU 路径 vs PCIe 拷贝、多卡（层切分 / 张量并行 / 专家并行）、prefill 与重读速度、投机解码、量化选型、KV 与提示缓存、NVMe 上的大 n-gram 表、引擎改动的基准方法与质量门禁；也适合把新模型移植进推理引擎前做规划。不适用于训练、提示工程或云 API 成本问题。

## What it does
只读参考型 skill：148 条实测假设，覆盖 8 个模型案例（DeepSeek V4.1 Flash、Qwen4-35B-A3B、GLM-5.3-Flash、MiniMax-M3.1-Flash、Ling-3.2-air 等），均在 1–4 张 RTX 3090 上测得，每条带结论、数据和测试条件，另有一节诚实的负面结果。

## Recipe / links
- Repo: https://github.com/alesha-pro/inference-optimization-playbook（根目录即 `SKILL.md`，另有 `AGENTS.md`）
- SKILL.md 给的路线：
  1. **Orient**：填 `protocol/situation-card.md`（模型、硬件、引擎与放置、负载、当前数据），末尾得到 `#offload #multi-gpu #agent` 这类标签行；
  2. **Locate**：打开 `playbook/00-start-here.md`，按 7 个问题或按症状进到 1–2 章；
  3. **Filter**：用标签 grep `ledger/hypotheses.md`，看在相同条件下已经试过什么，再对照最接近的 `cases/` 案例套用；
- 安装：把仓库目录放进 agent 的 skills 目录（如 `~/.claude/skills/`），或直接让 agent 读根目录的 `SKILL.md`。

## Why it made the cut
有完整 SKILL.md 和可执行的定位流程，材料是可复核的实测账本（含失败结果），场景非常明确；作者 3.7 万粉，源帖收藏多。对「消费级显卡 + CPU 卸载跑大 MoE」很实用。
