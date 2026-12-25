# weight-xray（免下载全量分片的 400B 开源大模型权重体检与无损剪枝 CLI + Skill）

**Tags:** llm, model-inspection, pruning, quantization, huggingface, cli, skill
**Source:** [@lasse_ai](https://x.com/lasse_ai/status/2135257527013007385) · 2026-12-22 14:14（Asia/Shanghai）
**Engagement:** ❤️73 🔁13 🔖56。仓库 [aktor-lab/weight-xray](https://github.com/aktor-lab/weight-xray)（11★ / 2 forks，MIT）。

## When to use
评估 Hugging Face 上的超大开源模型（最高可达 400B）或量化版本是否存在死神经元（dead neurons）、异常通道（outlier channels）、MoE 路由坍塌或范数尖峰，或想在不下载整套分片、无 GPU 环境下做确定性权重体检与无损剪枝时加载。

## What it does
- **免下载全量分片的 7 项确定性扫描**：仅需 Python 3.10+ 与 `numpy`（无需 GPU、`torch` 或 HF 登录），秒级检查死权重、离群通道、MoE 路由健康度与 norm spike，每项指标附带可核验凭据。
- **无损剪枝与自带 `SKILL.md`**：提供单命令 CLI（支持 `uvx` 零安装运行）并在仓库根目录附带 `SKILL.md`，便于 Agent 直接调用完成模型健康诊断报告。

## Recipe / links
- Repo: https://github.com/aktor-lab/weight-xray（11★ / 2 forks，MIT）
- SKILL.md: https://github.com/aktor-lab/weight-xray/blob/main/SKILL.md

## Why it made the cut
X 原帖高收藏（❤️73 🔁13 🔖56），切中大模型量化与权重体检痛点，零 GPU / 免下全量分片且仓库根目录即附带 MIT 开源 `SKILL.md`。
