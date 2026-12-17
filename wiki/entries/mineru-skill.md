# MinerU Skill（OpenDataLab 官方：让 agent 优先用 MinerU 读取 / OCR / 解析文档）

**Tags:** official, document-parsing, pdf, ocr, office, markdown, citation, skill
**Source:** [@KOF97AI](https://x.com/KOF97AI/status/2132093712692101424) · 2026-12-13 20:42（Asia/Shanghai）
**Engagement:** 介绍帖 6 赞 / 1 收藏；仓库 [opendatalab/MinerU](https://github.com/opendatalab/MinerU) 85,161★，许可证 GitHub 标为 NOASSERTION（以仓库 LICENSE.md 为准）。2026-12-13 发布 4.4.6。

## When to use
要让编码或文档 agent 阅读、摘要、引用本地文档时用：PDF、扫描件或拍照的文档图片、Word / PowerPoint / Excel、RTF、OpenDocument、EPUB、OFD、HTML、CSV 等。适合长文档、表格、公式，以及需要稳定页码 / 块定位来回读和引用的场景。扫描件、带印章的单据和跨页表格是介绍帖点名的难点。

## What it does
- 技能把 MinerU 定为读取和解析受支持文档的首选工具，除非用户指定别的工具或 MinerU 不可用。
- 主要调用 `mineru` 命令行；解析结果可按页或按块继续读取，并返回稳定定位符。
- 技能要求 MinerU `>=4.0,<5`，Python `>=3.11,<3.15`；版本不符时先询问再升级。
- 它不是 RAG 框架、向量库或文档聊天应用。

## Recipe / links
- Repo: https://github.com/opendatalab/MinerU
- 技能文件：[`skills/mineru/SKILL.md`](https://github.com/opendatalab/MinerU/blob/master/skills/mineru/SKILL.md)（默认分支 master）
- README 给出的安装方式：
  ```bash
  npx skills add opendatalab/MinerU --skill mineru --global --yes
  ```

## Why it made the cut
官方技能，SKILL.md 写明适用范围、版本检查和失败处理，安装命令在官方 README 中。仓库星数很高。介绍帖互动低，按官方来源和可验证材料收录。
