<!--
  Routine note: when new entries are added, update (1) the entry count in the badge and in "完整目录 Catalog（N 条）",
  (2) the "## 精选（按主题）· Picks by topic" bullets. Keep everything else as-is.
-->
<p align="center">
  <img src="assets/social-preview.png" alt="Agent Skills Wiki — hand-picked, installable agent skills mined from X" width="100%">
</p>

<h1 align="center">Agent Skills Wiki</h1>

<p align="center">
  <b>Hand-picked, installable agent skills (<code>SKILL.md</code>) for Claude Code, Codex, Cursor, Gemini CLI & more —<br>found on X within hours of launch, including the Chinese creator scene most English lists miss.</b><br>
  从 X 实时挖掘、人工筛过的 Agent Skills 百科：每条都有「何时用 / 怎么装 / 原帖出处 / 为何收录」。
</p>

<p align="center">
  <a href="wiki/Catalog.md"><img src="https://img.shields.io/badge/skills-859-2ea44f?style=flat-square" alt="Skills count"></a>
  <img src="https://img.shields.io/github/last-commit/hqzhon/agent-skills-wiki?label=updated&style=flat-square" alt="Last update">
  <img src="https://img.shields.io/badge/scans-3×%20daily-blue?style=flat-square" alt="Scanned 3x daily">
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square" alt="PRs welcome"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey?style=flat-square" alt="CC BY 4.0"></a>
  <a href="https://github.com/hqzhon/agent-skills-wiki/stargazers"><img src="https://img.shields.io/github/stars/hqzhon/agent-skills-wiki?style=flat-square" alt="Stars"></a>
</p>

<p align="center">
  <a href="wiki/Catalog.md"><b>📚 Full Catalog</b></a> ·
  <a href="wiki/digests/"><b>🆕 Latest finds</b></a> ·
  <a href="#-top-picks"><b>⭐ Top picks</b></a> ·
  <a href="#-quick-start"><b>🚀 Quick start</b></a> ·
  <a href="#-submit-a-skill--推荐一个-skill"><b>➕ Submit a skill</b></a>
</p>

**[→ 打开完整目录 Catalog（859 条）](wiki/Catalog.md)** · **[最新扫描摘要](wiki/digests/)** · 每天 8:00 · 14:00 · 20:00（Asia/Shanghai）增量更新

---

## Why this list / 为什么值得 Star

| | |
| --- | --- |
| 🕒 **Fresh** | Scanned from X three times a day. New skills land here hours after their author tweets them — not weeks later. <br>每天 3 次扫 X，作者发帖几小时内收录。 |
| ✅ **Curated, not dumped** | Each entry passes a quality bar: a real use case, concrete steps or a `SKILL.md`, and something verifiable (repo / gist). Ads and hype are skipped. <br>只收可复用配方，广告和空喊一律跳过。 |
| 🔗 **Traceable** | Every entry links to the original post **and** the upstream repo, with install commands. <br>每条链回原帖 + 上游仓库 + 安装命令。 |
| 🌏 **EN + 中文** | Covers both the English and the Chinese AI-builder scene (李继刚, 宝玉, 花叔, 公众号/小红书 tooling…). <br>中英文创作者一起覆盖，很多中文好 skill 英文列表里没有。 |

**If this saves you time, a ⭐ helps others find it.** 觉得有用就点个 Star，让更多人看到。

---

## 🚀 Quick start

1. Pick a skill from the **[Catalog](wiki/Catalog.md)** or the tables below. Each entry page has *When to use · What it does · Install · Why it made the cut*.
2. Install it. Most skill repos work with the open [`skills` CLI](https://github.com/vercel-labs/skills):
   ```bash
   npx skills add <owner>/<repo>          # e.g. npx skills add blader/humanizer
   ```
   Or copy the skill folder (the one containing `SKILL.md`) into your agent's skills directory, e.g. `~/.claude/skills/` (Claude Code) or `~/.codex/skills/` (Codex). Repos that ship a Claude Code plugin can also be added with `/plugin marketplace add <owner>/<repo>`. The entry page lists the exact command when the upstream repo documents one.
3. Ask your agent to do the task — the skill loads when its description matches.

> 中文：在 Catalog 里挑一条 → 照条目页的安装命令装上（多数可 `npx skills add 作者/仓库`）→ 直接让 agent 干活即可。

---

## ⭐ Top picks

Most-starred skills in the wiki (GitHub stars as of 2026-11-28). 按 GitHub Star 排序的高信号精选。

| Skill | Repo | ★ | What it does |
| --- | --- | --- | --- |
| [Matt Pocock Skills](wiki/entries/mattpocock-skills.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | 321k | Small, composable "skills for real engineers" |
| [Superpowers](wiki/entries/superpowers.md) | [obra/superpowers](https://github.com/obra/superpowers) | 316k | Brainstorm → plan → TDD delivery workflow |
| [ECC](wiki/entries/ecc.md) | [affaan-m/ECC](https://github.com/affaan-m/ECC) | 305k | Agent harness OS: skills, memory, hooks, review |
| [UI UX Pro Max](wiki/entries/ui-ux-pro-max.md) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 148k | Design-system intelligence for UI work |
| [gstack](wiki/entries/gstack.md) | [garrytan/gstack](https://github.com/garrytan/gstack) | 141k | Garry Tan's review / QA / shipping stack |
| [Addy Osmani Agent Skills](wiki/entries/addyosmani-agent-skills.md) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 116k | Engineering-lifecycle skill pack |
| [Taste Skill](wiki/entries/taste-skill.md) | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 113k | Art direction for non-generic frontends |
| [Impeccable](wiki/entries/impeccable.md) | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 108k | Frontend design vocabulary for agents |
| [HyperFrames](wiki/entries/hyperframes.md) | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 89.6k | HeyGen official: render HTML to video + agent skills |
| [Humanizer](wiki/entries/humanizer.md) | [blader/humanizer](https://github.com/blader/humanizer) | 68k | Remove 26 patterns of AI-sounding writing |
| [last30days](wiki/entries/last30days-skill.md) | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 67k | Research what Reddit / X / HN said in the last 30 days |
| [i-have-adhd](wiki/entries/i-have-adhd.md) | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | 62k | ADHD-friendly outputs: action first, no buried answers |
| [Marketing Skills](wiki/entries/marketingskills.md) | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 60k | CRO, copywriting, SEO, customer research |
| [Chrome DevTools MCP](wiki/entries/chrome-devtools-mcp.md) | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 59k | Official live-Chrome debugging MCP + 8 agent skills |
| [Open Code Review](wiki/entries/open-code-review.md) | [alibaba/open-code-review](https://github.com/alibaba/open-code-review) | 56.4k | Alibaba official hybrid code review CLI + agent skills |
| [agent-browser](wiki/entries/agent-browser.md) | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | 53.8k | Vercel Labs browser automation CLI for agents |
| [Obsidian Skills](wiki/entries/obsidian-skills.md) | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 52k | Official Obsidian vault skills (Markdown, Bases, Canvas) |
| [OpenMAIC](wiki/entries/openmaic.md) | [THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC) | 44.6k | Tsinghua multi-agent interactive classroom + setup/extension skills |
| [VoltAgent Awesome Agent Skills](wiki/entries/voltagent-awesome-agent-skills.md) | [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | 37.3k | Curated 1,497+ official & community agent skills |
| [HowToLiveLonger](wiki/entries/howtolivelonger.md) | [geekan/HowToLiveLonger](https://github.com/geekan/HowToLiveLonger) | 36.1k | Evidence-based longevity lookup for everyday habits |
| [Knowledge Work Plugins](wiki/entries/knowledge-work-plugins.md) | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | 35k | Anthropic's role-based skill plugins |
| [Vercel Agent Skills](wiki/entries/vercel-agent-skills.md) | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 34.9k | Official React / Next.js / Vercel deploy and optimize skills |
| [Frontend Slides](wiki/entries/frontend-slides.md) | [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | 32.9k | HTML decks from scratch or from PowerPoint, preview first |
| [video-use](wiki/entries/video-use.md) | [browser-use/video-use](https://github.com/browser-use/video-use) | 31k | Edit talking-head footage by chatting |
| [PM Skills](wiki/entries/pm-skills.md) | [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 28.3k | 72 PM decision skills / 9 plugins, companion to product-engineering |
| [planning-with-files](wiki/entries/planning-with-files.md) | [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | 28.2k | Crash-proof markdown plans that survive /clear |
| [/brag](wiki/entries/brag.md) | [latent-spaces/brag](https://github.com/latent-spaces/brag) | 23.0k | Turn a finished project into a short launch video |
| [img2threejs](wiki/entries/img2threejs.md) | [img2threejs/img2threejs](https://github.com/img2threejs/img2threejs) | 22.2k | Rebuild a reference image as a procedural, animation-ready Three.js model |
| [飞书 / Lark 官方 CLI Skills](wiki/entries/lark-cli-skills.md) | [larksuite/cli](https://github.com/larksuite/cli) | 18k | Official Feishu/Lark CLI + 26 agent skills |
| [AutoClip](wiki/entries/autoclip.md) | [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | 17.6k | Local-first long-video clipping into short-form packages |
| [NVIDIA Auto Ontology](wiki/entries/nvidia-auto-ontology.md) | [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology) | 16.2k | Official: build an ontology from metadata and expose it to agents |
| [no-ai-slop](wiki/entries/no-ai-slop.md) | [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop) | 13.8k | Edit out AI-writing patterns, keep the author's voice |
| [figures4papers](wiki/entries/figures4papers.md) | [ChenLiu-1996/figures4papers](https://github.com/ChenLiu-1996/figures4papers) | 11.8k | Publication-quality Matplotlib figures + a loadable skill |
| [Hugging Face Skills](wiki/entries/huggingface-skills.md) | [huggingface/skills](https://github.com/huggingface/skills) | 11.4k | Official Hub / datasets / training skills, start with hf-cli |
| [scroll-world](wiki/entries/scroll-world.md) | [oso95/scroll-world](https://github.com/oso95/scroll-world) | 11.0k | Scroll-scrubbed 3D-world landing pages |
| [Dashi PPT Skill](wiki/entries/dashi-ppt-skill.md) | [chuspeeism/dashi-ppt-skill](https://github.com/chuspeeism/dashi-ppt-skill) | 10.7k | Browser-editable decks, export real PPTX |
| [Claude for Legal](wiki/entries/claude-for-legal.md) | [anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal) | 10.1k | Official legal workflow plugins / 157 skills |
| [improve](wiki/entries/shadcn-improve.md) | [shadcn/improve](https://github.com/shadcn/improve) | 10k | Strong model audits & plans, cheap model executes |
| [Guizang Social Card Skill](wiki/entries/guizang-social-card-skill.md) | [op7418/guizang-social-card-skill](https://github.com/op7418/guizang-social-card-skill) | 8.2k | Xiaohongshu carousels & WeChat cover pairs |
| [Social Media Research Skills](wiki/entries/social-media-research-skills.md) | [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | 8.0k | Social research: outliers, comments, ads, trends (ScrapeCreators API) |
| [ljg-skills（李继刚）](wiki/entries/ljg-skills.md) | [lijigang/ljg-skills](https://github.com/lijigang/ljg-skills) | 7.7k | 26 atomic thinking / writing skills (中文) |
| [MengTo Skills](wiki/entries/mengto-skills.md) | [MengTo/Skills](https://github.com/MengTo/Skills) | 7.7k | Design+Code skill pack: HTML demos, 3D, illustration |
| [earshot](wiki/entries/earshot.md) | [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot) | 6.2k | Code-rendered sound effects plus listening tools for coding agents |
| [.NET Agent Skills](wiki/entries/dotnet-skills.md) | [dotnet/skills](https://github.com/dotnet/skills) | 5.9k | Official C# / MSBuild / NuGet skills with public evals |
| [Apple Design Skill](wiki/entries/apple-design-skill.md) | [dickwu/apple-design-skill](https://github.com/dickwu/apple-design-skill) | 5.3k | Cross-platform UI review against Apple's HIG |
| [Blender Skills（arjun988）](wiki/entries/blender-skills-arjun.md) | [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | 5.0k | 94 Blender MCP skills from blockout to engine export |
| [Seedance 2.0 Prompt Skill](wiki/entries/seedance2-skill.md) | [dexhunter/seedance2-skill](https://github.com/dexhunter/seedance2-skill) | 4.6k | Prompt writing for Jimeng Seedance 2.0, EN/ZH SKILL.md |
| [wechat-selkies](wiki/entries/wechat-selkies.md) | [nickrunning/wechat-selkies](https://github.com/nickrunning/wechat-selkies) | 4.5k | Docker WeChat/QQ desktop plus an agent skill to operate it |
| [sprite-gen](wiki/entries/sprite-gen.md) | [aldegad/sprite-gen](https://github.com/aldegad/sprite-gen) | 4.3k | One still image to a game-ready sprite atlas or transparent loops |
| [gzh-design-skill](wiki/entries/gzh-design-skill.md) | [isjiamu/gzh-design-skill](https://github.com/isjiamu/gzh-design-skill) | 4.3k | Markdown → WeChat 公众号-ready HTML (中文) |
| [Effective HTML](wiki/entries/effective-html.md) | [plannotator/effective-html](https://github.com/plannotator/effective-html) | 4.2k | HTML wireframes, prototypes, diagrams, one-pagers |
| [Modern Web Guidance](wiki/entries/modern-web-guidance.md) | [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) | 4.0k | Chrome + Edge + Firefox + MDN: use modern web APIs |

---

## 精选（按主题）· Picks by topic

> 以下为 Catalog 中近期高信号 / 官方包摘录。完整列表 → **[Catalog](wiki/Catalog.md)**

### 官方 / 厂商包
- [Android 官方 jetpack-compose-performance Skill](wiki/entries/jetpack-compose-performance.md) — 7 维度现代 Jetpack Compose 性能审计（`android skills add jetpack-compose-performance`）
- [同花顺 Financial-API Agent Skills](wiki/entries/hithink-financial-api-skills.md) — 官方 A 股金融数据 REST / MCP / CLI 技能包（MIT）
- [Squaremetry Agent Skills](wiki/entries/squaremetry-skills.md) — 官方 3 个 MIT 户型图技能：`.sqm` v1 读写、住宅面积规范校验与 22 工具 MCP
- [ANSYS PyMAPDL pymapdl-cli](wiki/entries/pymapdl-cli.md) — ANSYS 官方有限元求解器 CLI 技能，支持 APDL 转 Python 与批量仿真编排（ansys/pymapdl）
- [Neo4j Agent Skills（Neo4j 官方）](wiki/entries/neo4j-agent-skills.md) — Cypher、查询调优、图建模、GraphRAG、GDS、各语言驱动与 Aura 等 33 个技能（neo4j/agent-skills，132★，MIT）
- [TotalSegmentator Skill（官方）](wiki/entries/totalsegmentator-skill.md) — CT / MR 解剖与病灶分割、模态与期相判断、定量测量，配套 MCP（wasserth/TotalSegmentator，3,251★，Apache-2.0）
- [Autodesk APS Skills（Autodesk 官方）](wiki/entries/autodesk-aps-skills.md) — AutoCAD / Civil 3D / Plant 3D 插件开发 acad-dotnet 等 APS 技能
- [code-proof（Meta 开源）](wiki/entries/code-proof.md) — 用 Lean 4 在真实代码中找 Bug，并在 C 上证明其不存在（facebookresearch/code-proof，8★，Apache-2.0 附模型训练限制）
- [ACE Music V1 Flash](wiki/entries/acemusic.md) — 本地生成最长 10 分钟的整首歌、翻唱与歌曲库管理，附 acemusic Agent Skill（ACE-Music/ACE-Music-V1-Flash，2,410★，代码 Apache-2.0）
- [Imaging Data Commons Skill（NCI 官方）](wiki/entries/imaging-data-commons-skill.md) — 检索、筛选并准备下载 NCI Imaging Data Commons 的公开癌症影像数据，附许可核查、引用与 DICOM 预览（ImagingDataCommons/imaging-data-commons-skill，46★，MIT）
- [Unitree RobotSkills（宇树官方）](wiki/entries/unitree-robotskills.md) — 18 个机器人技能（画画、下棋、导航、家务整理等），SKILL.md + 工具，接 Claude Code / Codex（unitreerobotics/unitree_robotskills，202★，Apache-2.0；6 个 R1-D 家务技能真机验证未完成）
- [MinerU Skill（OpenDataLab 官方）](wiki/entries/mineru-skill.md) — 让 agent 优先用 MinerU 读取 / OCR / 解析 PDF、扫描件和 Office 文档，带稳定页 / 块定位（opendatalab/MinerU，85,161★，许可证 GitHub 标 NOASSERTION）
- [Matlantis Agent Skills（Matlantis 官方）](wiki/entries/matlantis-agent-skills.md) — 原子尺度材料模拟 16 个技能：结构搭建、优化、MD、NEB、吸附、物性分析与高通量流程，基于 PFP + ASE（matlantis/matlantis-agent-skills，22★，Apache-2.0；需 Matlantis 平台）
- [Microsoft Research Vibe Kit（微软研究院官方）](wiki/entries/microsoft-research-vibe-kit.md) — Aurora 天气、MatterGen 按性质生成晶体、BioEmu / Dayhoff 蛋白质、Promptions 共 5 个科研技能（microsoft/vibe-kit，38★，MIT；仓最近推送停在 2026-05-20）
- [FastAPI Skill（FastAPI 官方）](wiki/entries/fastapi-skill.md) — 随安装版本同步的 FastAPI 最佳实践技能（依赖注入、SSE、响应模型、OpenAPI 客户端），用 `uvx library-skills` 装（fastapi/fastapi 内 `fastapi/.agents/skills/fastapi/`，MIT）
- [NVIDIA Medical AI Skills（NVIDIA MedTech 官方）](wiki/entries/nvidia-medical-ai-skills.md) — 医学影像技能目录：16 个技能（DICOM 预检 / PHI 审计、CT/MR 分割与生成、胸片与病理推理等）+ 配套验证器和可回放证据包（NVIDIA-Medtech/medical-AI-skills，169★；代码 Apache-2.0，文档 / 技能 CC-BY-4.0；非临床诊断工具）
- [Langfuse Skills（官方）](wiki/entries/langfuse-skills.md) — 文档优先 + `@langfuse/cli` 做追踪埋点、提示管理、数据集与评测，另含从 LangSmith / Arize 等迁移技能（langfuse/skills，353★，MIT）
- [ACE-RTL（NVIDIA 官方）](wiki/entries/ace-rtl.md) — 用 Generator / Reflector / Coordinator 和真实 EDA 工具迭代修 RTL；默认走 NVIDIA Inference API，也可自备适配器（NVlabs/ACE-RTL，66★；代码 Apache-2.0，技能/文档 CC-BY-4.0 AND Apache-2.0。仓最近推送停在 2026-09-20）
- [migrate-post-quantum（Factory 官方）](wiki/entries/migrate-post-quantum.md) — 只读盘点量子脆弱的公钥用法，再对代码/配置开 PR；合并、轮换密钥和改生产必须人工批准（Factory-AI/migrate-post-quantum，本窗可见 0★，MIT）
- [Certora Post-Quantum Exposure Checker](wiki/entries/certora-pqc-exposure-checker.md) — 按 NSA PP-26-4956 盘点后量子暴露并写迁移优先级，不直接改代码（Certora/PostQuantumExposureChecker，7★，MIT；与 Factory 迁移技能互补）
- [Revenue Cloud Skills Library（Salesforce Labs）](wiki/entries/salesforce-revenue-cloud-skills.md) — 32 个产品目录 / 定价 / 计费 / 报价技能；改 org 需 Revenue Cloud 许可，须克隆整仓（41★，Apache-2.0）
- [Salesforce Skills and Plugins Library（Salesforce 官方）](wiki/entries/salesforce-skills.md) — Apex / Flow / SOQL / LWC / Agentforce 等开发技能与插件；仓库树 444 个 SKILL.md（顶层 skills/ 269 个），`npx skills add forcedotcom/sf-skills`（1,236★，Apache-2.0；与 Salesforce Labs 的 Revenue Cloud 专项不是同一仓）
- [OpenAI Plugins（官方）](wiki/entries/openai-plugins.md) — Codex 当前官方插件/技能示例；`openai/skills` 已弃用（openai/plugins，8,515★；根目录未见 LICENSE。本窗来自盘点帖）
- [MiniMax Skills（官方）](wiki/entries/minimax-skills.md) — 前端/全栈/移动端/Shader 与 MiniMax 多模态技能，项目标为 Beta（MiniMax-AI/skills，13,942★，MIT）
- [Venice Skills（官方）](wiki/entries/venice-skills.md) — Venice API 分面技能，与 swagger 同步（veniceai/skills，9★，MIT；社区信号仍薄）
- [fal.ai Skills（社区）](wiki/entries/fal-skills.md) — 经 genmedia CLI 调 fal 图像/视频/3D 配方（fal-ai-community/skills，288★，MIT；不是 fal-ai 官方 org 仓）
- [Higgsfield Skills（官方）](wiki/entries/higgsfield-skills.md) — 图像/视频、产品拍摄、无脸口播与品牌套件，需 Higgsfield CLI 与额度（higgsfield-ai/skills，2,132★，MIT；仓最近推送停在 2026-11-05）
- [Kling AI Skills（官方）](wiki/entries/kling-ai-skills.md) — 可灵官方 CLI 技能：文生图/视频、Omni 与动作控制；中国站与国际站账号和积分分开（klingai-tech/skills，2★，根目录未见 LICENSE）
- [Agent Toolkit for AWS（官方）](wiki/entries/aws-agent-toolkit.md) — AWS 官方 MCP / 技能 / 插件，覆盖选服务、IaC、serverless、Bedrock AgentCore 等（3,715★，Apache-2.0；本窗来自早报盘点，不是官方发帖）
- [Storybook Skills（官方）](wiki/entries/storybook-skills.md) — Storybook 11 自带：查组件文档、写/测 stories、UI 审阅；建议 `npx storybook automigrate skills` 与项目版本对齐（storybookjs/skills，5★，仓内未声明许可证）
- [Laravel Rust Skills（官方）](wiki/entries/laravel-rust-skills.md) — 新应用自带 8 个技能（含 v0.2.0 升级技能），按本机安装版本的框架文档写惯用 Laravel Rust（laravel/rust，2,340★，MIT）
- [Laravel Go Skills（官方）](wiki/entries/laravel-go-skills.md) — 与 Rust 包平行的官方 starter-kit 技能：按本机文档写惯用 Laravel Go，并可用 `upgrading-laravel-go` 升级到新版本（laravel/go，1,333★，MIT）
- [Laravel Agent Skills（官方）](wiki/entries/laravel-agent-skills.md) — 审 PHP/Laravel 改动、部署 Cloud、配置 Nightwatch、同步 starter kit（laravel/agent-skills，748★；根目录未见 LICENSE；与 laravel/rust 不是同一仓）
- [Docker Skills（官方）](wiki/entries/docker-skills.md) — Dockerfile / Compose / Sandboxes / Docker Agent（docker/skills，662★，Apache-2.0）
- [WordPress Agent Skills（官方）](wiki/entries/wordpress-agent-skills.md) — 区块、插件、REST/Abilities、WP-CLI 与 Playground（WordPress/agent-skills，2,423★，GPL-2.0-or-later）
- [dbt Agent Skills（官方）](wiki/entries/dbt-agent-skills.md) — 模型/测试、语义层、Mesh 与 Core→v2 迁移（dbt-labs/dbt-agent-skills，777★，Apache-2.0）
- [ClickHouse Agent Skills（官方）](wiki/entries/clickhouse-agent-skills.md) — 最佳实践、架构、chdb 与 clickhousectl（ClickHouse/agent-skills，581★，Apache-2.0）
- [GSAP Skills（官方）](wiki/entries/gsap-skills.md) — 时间线、ScrollTrigger 与已免费的全部插件（greensock/gsap-skills，19,448★，MIT）
- [Trail of Bits Skills（官方）](wiki/entries/trailofbits-skills.md) — 安全分析与审计的官方 marketplace（trailofbits/skills，8,618★，CC-BY-SA-4.0）
- [Browserbase Skills（官方）](wiki/entries/browserbase-skills.md) — 云端/本地浏览器自动化、追踪与调研（browserbase/skills，3,761★；根目录未见 LICENSE）
- [Lightpanda Agent Skill（官方）](wiki/entries/lightpanda-agent-skill.md) — 让 agent 用轻量无头浏览器 Lightpanda 读网页 / 做自动化：MCP、CLI fetch、CDP、WebDriver 与可重放的 PandaScript 怎么选（lightpanda-io/agent-skill，124★，Apache-2.0）
- [Stripe AI（官方支付与接入技能包）](wiki/entries/stripe-ai.md) — 支付 / 计费 / Connect / Stripe Apps 等 11 个官方技能，旧 toolkit 已弃用（2,101★，MIT）
- [Sentry Skills（Sentry 官方工程技能包）](wiki/entries/sentry-skills.md) — 约 40 个代码审查 / 提交 / PR / 安全审查技能，不是接入 Sentry 排障包（1,212★，Apache-2.0）
- [Meta VR Agentic Tools（官方）](wiki/entries/meta-vr-agentic-tools.md) — Quest / Horizon OS 开发技能 + metavr CLI / MCP（255★，Apache-2.0；仓最近推送停在 2026-09-24）
- [Safe Agent Skills（Safe 官方）](wiki/entries/safe-agent-skills.md) — 只读 Safe 状态、解码 calldata 并提出交易，不能代签（1★，MIT）
- [gemini-frontend-design（Google 官方）](wiki/entries/gemini-frontend-design.md) — 按主题定制视觉方向、渲染后自检的前端设计 skill
- [Gemini Deep Research Skill（Google 官方实验）](wiki/entries/gemini-deep-research.md) — 约 16 行把编程代理变成多路调研员，强调一手来源与引用（google-gemini/demolab，974★，Apache-2.0；介绍帖约 2,000 赞）
- [nano-banana-parallax（Google Gemini DemoLab）](wiki/entries/nano-banana-parallax.md) — 滚动驱动的 4K 多层 2.5D 视差叙事站：先规划 5–6 屏的远 / 中 / 近分层，用 Nano Banana 3 出透明图层，Playwright 查对比度（正文 ≥ 4.5:1）。同仓另有已收录的 deep-research、frontend-design（google-gemini/demolab，5,935★，Apache-2.0；README 声明不是 Google 官方支持的产品；需 GEMINI_API_KEY）
- [Anneal Agent Skills（Google）](wiki/entries/anneal.md) — Rust 形式化验证配套 6 个技能：写 Lean 规格、推进证明、边界审计、改动审查与信任边界审查（google/anneal，1,819★，Apache-2.0；alpha，回执会写明已证明 / 假定 / 未成立）
- [ECMWF Weather Skills（官方）](wiki/entries/ecmwf-weather-skills.md) — 预报 / ERA5 / Destination Earth / MARS 等天气数据技能 + 可选 MCP（23★，Apache-2.0；项目标为 Emerging）
- [Wallet Theft Detective（GoPlus 官方）](wiki/entries/wallet-theft-detective.md) — 只读排查加密资产被盗可能原因，不读私钥或钱包文件（5★；许可未在 GitHub 明确标出）
- [Binance Skills Hub（官方）](wiki/entries/binance-skills-hub.md) — 用自然语言查行情、盘口、钱包和链上信号；下单/划转必须另加人工审批（1,233★；根目录未见 LICENSE）
- [Science Skills（Google DeepMind 官方）](wiki/entries/science-skills.md) — 文献库 / 蛋白与基因组公共库 / AlphaGenome 等约 40 个科研技能（3,536★，Apache-2.0；部分需 API key）
- [Open Code Review（阿里官方）](wiki/entries/open-code-review.md) — 确定性规则 + LLM 的行级代码审查 CLI 与两种 Agent Skill（56,426★，Apache-2.0；需 ocr CLI / 模型端点）
- [Gemma Skills](wiki/entries/gemma-skills.md) — Gemma 4 应用开发与微调（LoRA/QLoRA/DPO/GRPO）；仓库在 google-gemma 下，但 README 写明不是 Google 官方支持的产品（1,074★；根目录无 LICENSE）
- [gh（GitHub CLI 官方）](wiki/entries/gh-cli-skill.md) — agent 正确用 `gh`：JSON 输出、分页、`gh api` 兜底
- [Modern Web Guidance（浏览器厂商官方）](wiki/entries/modern-web-guidance.md) — 让编码 agent 用原生 Web API，附 legacy-scan
- [improve（shadcn）](wiki/entries/shadcn-improve.md) — 强模型审计写计划、便宜模型执行
- [.NET Agent Skills（官方）](wiki/entries/dotnet-skills.md) — C# / MSBuild / 升级迁移，附公开评测看板
- [NestJS Agent Skills（官方）](wiki/entries/nestjs-agent-skills.md) — 6 个技能按当前 Nest API 写接口/认证/数据/测试/上线（145★，MIT；本窗新发布）
- [Mapbox Agent Skills（官方）](wiki/entries/mapbox-agent-skills.md) — Web / iOS / Android / Flutter 地图开发技能 + Mapbox MCP（87★，MIT）
- [vela-agent-skills（LuxAlgo 官方）](wiki/entries/vela-agent-skills.md) — 金融图表库自带 6 个 skill + llms.txt，避免模型编过时 API（1,378★，Apache-2.0）
- [Meteor Agent Skills（官方）](wiki/entries/meteor-agent-skills.md) — Meteor 3 开发与迁移 17 技能
- [last30days](wiki/entries/last30days-skill.md) — 近 30 天 Reddit / X / Polymarket 真实讨论调研
- [Agent Reach](wiki/entries/agent-reach.md) — 多平台只读搜索/阅读（X / Reddit / B 站 / 小红书等），CLI + 技能 + MCP（Panniantong/Agent-Reach，116,855★，MIT；不要从 PyPI 装同名包）
- [Horizon](wiki/entries/horizon.md) — 自托管新闻雷达：多源聚合、中英简报，附可加载 horizon 技能（Thysrael/Horizon，15,605★，MIT）
- [Gemini API Skills（Google 官方）](wiki/entries/gemini-skills.md) — Gemini API / 媒体生成 CLI
- [Expo Skills（官方）](wiki/entries/expo-skills.md) — React Native / EAS
- [Vercel Agent Skills（官方技能包）](wiki/entries/vercel-agent-skills.md) — React / Next.js 性能规则、Vercel 部署与成本审计（34,881★；与 skills CLI、agent-browser 不是同一个仓）
- [Hugging Face Skills（官方）](wiki/entries/huggingface-skills.md) — 先装 hf-cli，再按需加数据集/训练/Spaces 技能（11,397★，Apache-2.0）
- [Cloudflare Skills（官方）](wiki/entries/cloudflare-skills.md) — Workers / Agents SDK / Wrangler，插件可带 MCP（3,450★，Apache-2.0）
- [Microsoft Skills（Azure / Foundry 官方）](wiki/entries/microsoft-skills.md) — 约 175 个 Azure SDK / Foundry 技能，有文档站（3,245★，MIT；与 APM、SkillOpt 互补）
- [Supabase Agent Skills（官方）](wiki/entries/supabase-agent-skills.md) — Auth / RLS / Edge Functions 等 + Postgres 实践（3,136★，MIT）
- [HashiCorp Agent Skills（官方）](wiki/entries/hashicorp-agent-skills.md) — Terraform 16 + Packer 4（939★，MPL-2.0）
- [Firebase Agent Skills（官方）](wiki/entries/firebase-agent-skills.md) — Auth / Firestore / Analytics / Rules 等 14 个技能（529★，Apache-2.0）
- [NVIDIA Agent Skills（官方）](wiki/entries/nvidia-skills.md) — CUDA / Physical AI
- [NVIDIA Auto Ontology（官方）](wiki/entries/nvidia-auto-ontology.md) — 从企业元数据自动建本体，经 MCP/CLI/技能给 agent 做可验证的问数（16,159★，Apache-2.0；与 CUDA/Physical AI 的 nvidia-skills 不是同一包）
- [Loom Skills（AMD Loom）](wiki/entries/loom-skills.md) — 在 Strix Halo 等设备上移植/优化模型并对照 llama.cpp 测速
- [global-stock-data](wiki/entries/global-stock-data.md) — 美股/港股等公开数据工具包（官方源优先、零鉴权，~1881★）；内嵌 Python 会联网，先审权限
- [financial-statements（Anthropic 官方）](wiki/entries/anthropic-financial-statements.md) — 按期间整理三张表和差异分析，不编行情
- [xlsx-author（Anthropic 官方）](wiki/entries/anthropic-xlsx-author.md) — headless 生成可复核的 Excel 文件
- [claude-bughunter](wiki/entries/claude-bughunter.md) — 授权漏洞狩猎 / 红队技能包（83 个 skill，~5858★）
- [Google Cloud Skills（官方）](wiki/entries/google-cloud-skills.md) — IAM Helper 等
- [Chrome DevTools MCP（官方）](wiki/entries/chrome-devtools-mcp.md) — 实况 Chrome 调试 MCP + 8 个 skill（LCP / 无障碍 / Cookie / 内存泄漏，59k★，Apache-2.0；默认采集用量统计，可关闭）
- [RoboDK Agent Skills（官方）](wiki/entries/robodk-agent-skills.md) — 用自然语言搭工位、写 API、生成机器人程序（10★，MIT；仓最近推送停在 2026-10-06）
- [Google Cloud HPC Skills（官方 gke-batch-hpc）](wiki/entries/google-cloud-hpc.md) — GKE 批处理/HPC 队列、MPI、Kueue；SC26 与 Cluster Toolkit 配对（约 24.4k★）
- [migrate-to-rust（Google 官方）](wiki/entries/migrate-to-rust.md) — 克隆/本地遗留代码迁到 100% Safe Rust：先确认构建命令，再基准、自愈测试和 PGO，并出对照 HTML 报告（google/skills，约 25.2k★，Apache-2.0）
- [Google Workspace CLI Skills（gws）](wiki/entries/google-workspace-cli-skills.md) — Gmail/Calendar/Drive 等 ~95 skills
- [飞书 / Lark 官方 CLI Agent Skills](wiki/entries/lark-cli-skills.md) — 200+ 命令 + 26 个飞书办公 skill，可 dry-run
- [douyin-open-cli（抖音开放平台官方）](wiki/entries/douyin-open-cli.md) — 官方 CLI 安装时自动落下配套 Agent Skill，扫码授权后可查作品、搜索、评论和 AI 分身；写入操作需确认（技能随官方安装包分发，无公开 GitHub 仓库）
- [xurl（X 官方 API CLI）](wiki/entries/xurl.md) — curl 风格访问正式 X API，自带 `SKILL.md`；需开发者 App 与 OAuth，按用量计费（xdevplatform/xurl，1,398★，MIT；不要在 agent 会话里读取 `~/.xurl/`）
- [Remotion Agent Skills（官方）](wiki/entries/remotion-skills.md) — React 视频创作与渲染
- [fframes](wiki/entries/fframes.md) — 用 Rust/SVG 写代码出视频，官方 `fframes-video` 技能；作者自称渲染比 Remotion 快 30 倍以上（未复测）（dmtrKovalenko/fframes，4,859★，MIT）
- [Remocn](wiki/entries/remocn.md) — 从约 935 个 MIT 组件做 Remotion 演示/发布视频，先分镜再写代码（1,869★，MIT；公司规模 >3 人需 Remotion 付费许可）
- [ElevenLabs Skills（官方）](wiki/entries/elevenlabs-skills.md) — 语音 / 实时音频
- [Anthropic Knowledge Work Plugins](wiki/entries/knowledge-work-plugins.md) — Cowork 角色技能包
- [Claude for Legal（Anthropic 官方）](wiki/entries/claude-for-legal.md) — 12 个法律插件 / 约 157 个技能；输出仅为供律师复核的草稿（10,078★，Apache-2.0）
- [You.com Agent Skills（官方）](wiki/entries/youdotcom-agent-skills.md) — 实时网页搜索 / 抽取 / 带引用调研与财经技能（108★，MIT；基础搜索可用免费 MCP profile）
- [Weaviate Agent Skills（官方）](wiki/entries/weaviate-agent-skills.md) — 查询/管理 Weaviate 向量库与导入数据（104★，BSD-3-Clause）
- [Oxylabs Web API Skills（官方）](wiki/entries/oxylabs-web-api-skills.md) — 实时网页搜索与读页，需 Oxylabs Web API key（14★，MIT；商业 API）
- [ADE Document Processing Skills（LandingAI 官方）](wiki/entries/ade-document-processing-skills.md) — 把复杂文档抽成可追溯结构化数据，需 VISION_AGENT_API_KEY（71★，MIT；有免费试用）
- [agent-browser（Vercel Labs）](wiki/entries/agent-browser.md) — 给 agent 用的浏览器自动化 CLI + 配套 skills（53,798★，Apache-2.0）
- [HyperFrames（HeyGen 官方）](wiki/entries/hyperframes.md) — 把 HTML 渲染成片的官方技能/工具（89,560★，Apache-2.0）
- [CF Daml Skill（Canton Foundation DevRel）](wiki/entries/cf-daml-skill.md) — Canton Network 上编写/审阅 Daml 合约，v2.0.0 覆盖 3.5–3.7（4★，Apache-2.0）
- [Microsoft SkillOpt](wiki/entries/microsoft-skillopt.md) — 训 Skill.md、不动权重
- [PixiJS Skills（官方）](wiki/entries/pixijs-skills.md) · [Android Official Skills](wiki/entries/android-official-skills.md) · [Compose Skill（Jetpack Compose 七件套）](wiki/entries/compose-skill.md)
- [Tailscale Skill（官方）](wiki/entries/tailscale-skill.md) — networking / tsnet / k8s
- [h3-image-prompt-writing（MiniMax 官方）](wiki/entries/minimax-h3-image-prompt-writing.md) — 一句想法扩写成 H3-Image 长提示词，可直接调 API 出图
- [Image Prompt Reverse](wiki/entries/image-prompt-reverse.md) — 从参考图反推整图/画风/构图/修词提示词，附 17 组对照画廊（1,192★，GPL-3.0）
- [Stitch Skills（Google Labs 官方）](wiki/entries/stitch-skills.md) — 配合 Stitch MCP 出设计再出 React/RN 代码（16 个 skill，~9447★）；仓最近推送停在 2026-08-17
- [Motion Design Skill（LottieFiles 官方）](wiki/entries/motion-design-skill.md) — 实现无关的 UI 动效原则：时长/缓动/迪士尼 12 原则与编排配方（3,206★，MIT；仓最近推送停在 2026-05-18）
- [Motion Design Skills（iart）](wiki/entries/motion-design-skills.md) — 9 个技能：原则/美术指导 + After Effects / Remotion / logo 与循环背景（iart-ai/motion-design-skills，296★，MIT；与 LottieFiles 官方原则包不是同一仓）
- [First Principles Tutor](wiki/entries/first-principles-tutor.md) — 不给现成答案，用第一性原理逼你自己重建概念（6★，MIT；与 Jane Street 家教包不是同一仓库）
- [Jane Street Socratic Tutor（官方）](wiki/entries/janestreet-agent-skills.md) — 苏格拉底式家教：诊断、0–5 技能图、间隔复习
- [FlyAI（飞猪官方旅行搜索）](wiki/entries/flyai-skill.md) — 自然语言查机票/酒店/火车，结构化可预订结果
- [campus-recruiting-skill](wiki/entries/campus-recruiting-skill.md) — 中国非技术岗校招：核岗/简历/面试/Offer（不代投）
- [kr-career-skill](wiki/entries/kr-career-skill.md) — 韩国就业/跳槽：找匹配职位、公司分析、自荐草稿（不代投；新建仓，14★）
- [Itential Infrastructure Agent Skills（官方）](wiki/entries/itential-infra-agent-skills.md) — 40 个网络/基础设施操作技能、153 份厂商参考（Apache-2.0；新公开推广，1★）

- [equity-research（Anthropic × LSEG）](wiki/entries/anthropic-lseg-equity-research.md) — 一致预期 + 基本面 + 价格 + 宏观的研究快照（需 LSEG MCP）
- [dcf-model（Anthropic 官方）](wiki/entries/anthropic-dcf-model.md) — SEC + 研报取数，公式化 DCF 与敏感性分析
- [audit-xls（Anthropic 官方）](wiki/entries/anthropic-audit-xls.md) — 选区到整本模型的公式与勾稽审计，先报告不擅自改表
- [3-statement-model（Anthropic 官方）](wiki/entries/anthropic-3-statement-model.md) — 在已有模板里用公式填通三张表，禁止把算死的数字写入预测格
- [earnings-analysis（Anthropic 官方）](wiki/entries/anthropic-earnings-analysis.md) — 已覆盖公司的季报更新备忘（8–12 页，强制可点击引用）
- [ib-check-deck（Anthropic 官方）](wiki/entries/anthropic-ib-check-deck.md) — 路演/投资者演示稿只读质检：跨页数字、叙事与图表、语域和版式
- [thesis-tracker（Anthropic 官方）](wiki/entries/anthropic-thesis-tracker.md) — 组合/观察名单投资论点跟踪：支柱、催化剂、否决条件
- [portfolio-monitoring（Anthropic 官方）](wiki/entries/anthropic-portfolio-monitoring.md) — 组合公司月/季财务包对照预算和上期，红黄绿标出差异和契约风险（41,577★，Apache-2.0）
- [unit-economics（Anthropic 官方）](wiki/entries/anthropic-unit-economics.md) — SaaS/订阅的 ARR 桥、cohort、LTV/CAC 与净留存，判断收入质量（41,578★，Apache-2.0；不抓行情，口径要自己核）
- [Claude Trading Skills](wiki/entries/claude-trading-skills.md) — 74 个长线投资 + 波段流程技能（非自动下单，~4804★）
- [郑希观点库（zhengxi-views）](wiki/entries/zhengxi-views.md) — 可溯源检索易方达基金经理郑希的公开观点、方法与持仓，并可按该框架对比基金（1,778★；代码 MIT，仅供研究学习，非投资建议）

### 设计 / UI / 品味
- [nb3-pixel-scene-craft](wiki/entries/nb3-pixel-scene-craft.md) — 3D 灰模 / 2D 布局转 2:1 等距像素游戏场景与局部修补技能（MIT）
- [CozyClay Agent Skills](wiki/entries/cozyclay-agent-skill.md) — 浏览器 3D 预演 + MCP + Agent Skill，为 AI 视频先定运镜与站位（AGPL-3.0）
- [gridlines](wiki/entries/gridlines.md) — 沿界面画参考线，找出没对齐的元素并修 padding，附测量脚本与截图报告（pritamux/gridlines，288★，MIT）
- [Accessibility Agents](wiki/entries/accessibility-agents.md) — WCAG 2.2 AA 无障碍审查技能集，带编辑门禁与扫描器（Community-Access/accessibility-agents，476★，MIT）
- [anime-character-studio](wiki/entries/anime-character-studio.md) — 从角色原画或旋转视频，在 Blender 里做可编辑、可绑定的动漫风 3D 角色（32★，未声明许可证）
- [blender-anything](wiki/entries/blender-anything.md) — 手机拍一段真实场景 → 在 Blender 里按真实尺寸重建，相机路径与光照对齐原片，并标注实测 / 估计 / 猜测（TiElixir/blender-anything，314★，MIT）
- [God's Eye in Design](wiki/entries/gods-eye-in-design.md) — 按 revenue、rhythm、rigor 三轮审查、打分并改进已有界面，保留原有风格（carlosphyll/gods-eye-in-design，3★，MIT）
- [Anyone3D](wiki/entries/anyone3d.md) — 一张人像照片 → GPT Image 表情设定图 → Blender 可编辑表情的 3D 头（CharlieDreemur/Anyone3D，213★，MIT）
- [be-creative](wiki/entries/be-creative.md) — 先发散出正交概念、禁用 AI 默认套路，再过可用性与移动端质检，避免「精致但无惊喜」（prayushkale/be-creative，0★，MIT）
- [Sprite Style Transfer](wiki/entries/sprite-style-transfer.md) — 零训练把立绘迁移到现有游戏角色表画风，并拆出 Spine / Live2D 透明部件（hunmer/sprite-style-transfer，56★）
- [no-slop-ui](wiki/entries/no-slop-ui.md) — 前端设计与 UI 审查：检查仪表盘、表单、表格的响应式布局、层级和缺失状态，避开通用 AI 套路（LeoStehlik/no-slop-ui，191★，MIT）
- [Deterministic Pixel Art](wiki/entries/deterministic-pixel-art.md) — 让 agent 画可编辑像素画，并只改指定像素、其余逐像素不变（Chenamel/deterministic-pixel-art，16★，MIT）
- [claymation](wiki/entries/claymation.md) — 一句话生成定格黏土风 three.js 场景、循环、网页或小游戏，不用 3D 模型或图像 / 视频 AI（fournarin/claymation，37★，MIT）
- [Kinetic2D Skill](wiki/entries/kinetic2d-skill.md) — 一张角色图 → 分层 PNG、rig.json 与 Cubism 兼容 PSD 的 Live2D 风格 2.5D 模型，带人工检查点（leozanee/kinetic2d-skill，8★，MIT）
- [lieflat-less-ai-tone](wiki/entries/lieflat-less-ai-tone.md) — 中文成稿去 AI 味：脚本检测 + 语义判读出报告，用户确认后按白名单改写并复测（larashero3-dotcom/lieflat-less-ai-tone，10,711★，CC BY-NC 4.0，商用需授权）
- [Design Hillclimb](wiki/entries/design-hillclimb.md) — 其他模型当评委盲评新旧截图，多数选新版才保留，否则回退（amElnagdy/design-hillclimb，49★，MIT）
- [Live2D From Image](wiki/entries/live2d-from-image.md) — 一张角色插画 / PNG 部件 / PSD → 绑定好的 Live2D Cubism 5 模型与 VTube Studio 文件夹（shino369/live2d-from-image，86★，MIT）
- [NB3 Pixel Character Craft](wiki/entries/nb3-pixel-character-craft.md) — Nano Banana 3 + CC0 灰模做 8 向 / 4 向像素角色精灵表（cayden970207/nb3-pixel-character-craft，341★）
- [PPT Master](wiki/entries/ppt-master.md) — 主题 / PDF / DOCX → 原生可编辑 .pptx，含图片重建、美化、模板与旁白动画路线（hugohe3/ppt-master，84,384★，MIT）
- [Icon Design](wiki/entries/icon-design.md) — 匹配现有图标体系补画 SVG 图标、审查不一致并交付（Jaksenc/icon-design，749★，MIT）
- [App Store Screenshots](wiki/entries/app-store-screenshots.md) — 搭 Next.js 截图编辑器，真机框 + 多语言，按 App Store / Google Play 尺寸一键导出（ParthJadhav/app-store-screenshots，8,270★，MIT）
- [Unrender](wiki/entries/unrender.md) — 照片写成 Blender Python 代码，Cycles 写实渲染并出新视角视频，分阶段渲染—对比—改代码（chingswy/unrender，107★，MIT）
- [Lida 3D 角色制作流程](wiki/entries/lida-avatar-workflow.md) — AI 生成网格在 Blender 精修手 / 脸 / 头发 / 服装后导出 VRM，45 章图解 + 检查脚本（Lida-V/3DCharaMakeSkills-Lida，99★，署名许可）
- [ibelick Skills](wiki/entries/ibelick-skills.md) — 14 个技能：从站点/图片抽出品味、清理 UI / 无障碍 / 元数据，并做设备框和产品片（ibelick/skills，1,716★，MIT；2026-11-30 建仓）
- [Apple Design Skill](wiki/entries/apple-design-skill.md) — 按苹果 123 页 HIG 审 Flutter / RN / Tauri / Electron / SwiftUI 等界面（dickwu/apple-design-skill，5,273★，MIT；与已收的小号 HIG 包不是同一仓）
- [Motion Video Kit](wiki/entries/motion-video-kit.md) — 商业宣传片：制作者≠评审的 Gauntlet 循环 + 动效 / 声音 / 冻帧响度可测门槛（echris6/motion-video-kit，1,498★，MIT）
- [pixelcore](wiki/entries/pixelcore.md) — 零依赖 WebGL2 引擎现算光照的像素画 / 像素游戏 / 循环动画，带自检脚本（405★，MIT；12-04 新建仓）
- [unprompted](wiki/entries/unprompted.md) — 40 条反套路规则 + 6 种 WCAG 原型，导出 Tailwind v4 / shadcn，并带 slop 检查与对比度门禁（516★，MIT）
- [Scrolltide AI Studio](wiki/entries/scrolltide-ai-studio.md) — 从 9 个真实滚动作品改出「滚动时会表演」的落地页（432★；技能 MIT，`library/` 另有许可）
- [swiftui-microinteractions](wiki/entries/swiftui-microinteractions.md) — 按一句话生成带弹簧物理和触觉反馈的 SwiftUI 微交互（141★，MIT；与 SwiftUI Pro 互补，开源技能不含付费 Pro）
- [paper-vinyl（唱片折纸）](wiki/entries/paper-vinyl.md) — 按一首歌的音色和节奏做会展开的黑胶纸剧场，Blender 渲染（70★，MIT）
- [Ref-to-PPTX](wiki/entries/ref-to-pptx-skill.md) — 先上传视觉参考，再做成 HTML 预览和可编辑 PPTX（328★，MIT）
- [jinba-consulting-pptx-skill](wiki/entries/jinba-consulting-pptx-skill.md) — 咨询规约 + 机械检查 + 65 型 HTML 零件；现为 PolyForm Noncommercial，商用需授权（1,681★）
- [hire-your-mck](wiki/entries/hire-your-mck.md) — 前麦肯锡顾问的咨询风幻灯片技能：先确认故事线，行动标题，可编辑 PPTX，另附逐页来源 Excel；没有来源的数字标成待补（brianlee0113/hire-your-mck，516★，MIT；与麦肯锡无关联）
- [Animation Principles](wiki/entries/animation-principles.md) — 迪士尼 12 原则拆成约 144 个可按技术栈挑选的动效技能（642★，MIT；不要一次全装）
- [generate-icons](wiki/entries/generate-icons.md) — 先按设计系统出 6–8 个样例，确认后再画完整图标库（173★，MIT）
- [sepia（去 AI 味写作）](wiki/entries/sepia.md) — 叙事架构层去 AI 味
- [Humanizer（blader）](wiki/entries/humanizer.md) — 26 种 AI 写作痕迹改写，~67k★ · 日语版思路见 [yomiyasu](wiki/entries/yomiyasu.md)
- [UX Writing Skill](wiki/entries/ux-writing-skill.md) — 按钮/错误/空状态等界面微文案框架（268★，MIT；与 ux-audit 分工不同）
- [ai-writing](wiki/entries/ai-writing.md) — 先砍篇幅和清晰度，再去 AI 腔（与 Humanizer 互补）
- [gzh-design-skill](wiki/entries/gzh-design-skill.md) — Markdown 一键排成公众号可粘贴 HTML，6 套主题
- [Taste Skill](wiki/entries/taste-skill.md) — 艺术指导 + 去 AI 味前端
- [antialgorithm](wiki/entries/antialgorithm.md) — 先点名模型的第一平均解，再按项目上下文离开它（707★，MIT）
- [baoyu-design / Open Artifact（本地 Claude Design）](wiki/entries/baoyu-design.md) — 幻灯片 / Dashboard / HTML；项目已重建为 JimLiu/open-artifact
- [Impeccable](wiki/entries/impeccable.md) — 前端设计词汇表
- [ip-as-logo](wiki/entries/ip-as-logo.md) — 极简 IP 吉祥物 Logo：三方向、六候选、严格复杂度预算
- [Logo Design Skill](wiki/entries/logo-design-skill.md) — brief 到可交付 SVG 标识与套件，附 1,400+ 参考库（只学习不复制；7,675★，MIT）
- [Frontend Slides](wiki/entries/frontend-slides.md) — 先出视觉预览再生成可离线打开的 HTML 幻灯片，也可转 PPT（32,869★，MIT；仓最近推送停在 2026-06-23）
- [unslop](wiki/entries/unslop.md) — 把 vibecoded 的 AI 味 UI 逐轮改成有性格的设计
- [unslop-ui](wiki/entries/unslop-ui.md) — 1.0 起只需贴仓库链接：按编号规则去掉界面/图表里的 AI 痕迹（含默认去掉卡片边缘粗色条），建完一屏后也可自行触发（867★，MIT；与 heydamir/unslop 互补）
- [unslop-anything](wiki/entries/unslop-anything.md) — 先查真实差评里的 UX 故障，再修 Web/移动端的 AI 味界面（358★，MIT；与 unslop、unslop-ui 不是同一仓库）
- [no-ai-slop](wiki/entries/no-ai-slop.md) — 去写作 AI 味并保留个人声音，可只检测不重写（13,773★，MIT；针对文案，不是 UI）
- [Anti-Slop](wiki/entries/anti-slop.md) — 四步去 AI 味写作，并用零依赖检查器把门（0★，MIT；与 Stop Slop / no-ai-slop 不是同一仓库）
- [humanizer-lint](wiki/entries/humanizer-lint.md) — 本地零依赖文案检查器（8 种语言规则包），只标不改写（117★，MIT；与 Humanizer / Anti-Slop 互补）
- [Guizang Social Card Skill](wiki/entries/guizang-social-card-skill.md) — 小红书图文 / 公众号 21:9+1:1 封面对（8,249★，AGPL-3.0）
- [User Interview Guide skill](wiki/entries/user-interview-skill.md) — 把学习目标写成中性的 1:1 访谈提纲（118★，Apache-2.0）
- [open-diagram](wiki/entries/open-diagram.md) — 会测量标签并自检布局的架构图 / 系统图，输出 SVG/PNG（373★，MIT）
- [UI UX Pro Max](wiki/entries/ui-ux-pro-max.md) — 设计系统智能技能 + CLI
- [oil-ui](wiki/entries/oil-ui.md) — UI 方向探索与并排对比
- [Oil Slide](wiki/entries/oil-slide.md) — 先画出整套设计稿，确认后再做成可改字的 HTML 幻灯片或 PPTX，也支持 3:4 小红书图文（149★，MIT）
- [Glisse](wiki/entries/glisse.md) — 把 Apple Liquid Glass 做成 React 组件，并教 agent 选对控件和主题（877★，MIT）
- [Emil Kowalski Skills](wiki/entries/emilkowalski-skills.md) — UI / 动效 taste
- [jakubkrehel/skills（Interface Skills）](wiki/entries/jakubkrehel-skills.md) — a11y / 字体 / 布局
- [Apple Human Interface Skills](wiki/entries/apple-human-interface-skills.md) — Apple HIG
- [Apple App Intents Skill](wiki/entries/apple-app-intents-skill.md) — 给 iOS 应用加 App Intents / Siri / Shortcuts / App Schemas（9★，MIT）
- [design-apps-with-imagegen（swyx）](wiki/entries/design-apps-with-imagegen.md) — 图像探索 → 真实现产品
- [garden-skills（ConardLi）](wiki/entries/garden-skills.md) — 网页设计 / RAG / 生图 / 动效小花园
- [萝卜 PPT](wiki/entries/luobo-ppt.md) — 生成 / 照参考图美化原生可编辑 PPTX
- [GordenPPTSkill](wiki/entries/gorden-ppt-skill.md) — 中文商务模板 + 只改文字（非商业许可）
- [Dashi PPT Skill（大师 PPT）](wiki/entries/dashi-ppt-skill.md) — 浏览器逐页改稿，导出可编辑 PPTX（AGPL-3.0）
- [PPT Agent Skill](wiki/entries/ppt-agent-skill.md) — 一句话调研后出 HTML 预览和可编辑 PPTX，26 风格 / 18 图表（217★，MIT）
- [Web Deck](wiki/entries/web-deck.md) — 单文件离线 WebGL2 交互演示，带视觉质检（0★，MIT；不是静态 PPT）
- [posts.design Skills](wiki/entries/posts-design-skills.md) — 按真实品牌发布作参考做海报 / OG / 头图，技能开源但走托管 MCP（74★，MIT；免费档有 credits）
- [Kubai Icons](wiki/entries/kubai-icons.md) — 统一画风动态/静态功能图标 skill + 2600+ 开源图标
- [Awesome Design Skills](wiki/entries/awesome-design-skills.md) — 67 套设计系统 SKILL.md + DESIGN.md（npx 拉取）
- [design.how](wiki/entries/design-how.md) — 从已有应用 UI 搭建并迁移设计系统，默认写在 run branch（453★）
- [Motion Design Skill（LottieFiles 官方）](wiki/entries/motion-design-skill.md) — 先按原则选时长/缓动/编排，再写 CSS/Motion/GSAP/Lottie 等实现（3,206★）
- [claude-drawing-skill](wiki/entries/claude-drawing-skill.md) — 不用生图模型，numpy + Pillow 在 CPU 上按 83 种画风作画，可回放作画过程（260★，MIT）
- [Stageshow](wiki/entries/stageshow.md) — 像真产品的假 UI 插画 / 光标演示
- [stack-diagram](wiki/entries/stack-diagram.md) · [svg-diagram](wiki/entries/svg-diagram.md) — 架构图 / SVG 图解（带 lint 自检）
- [Floorplan](wiki/entries/floorplan.md) — 从真实代码画出大白话交互地图
- [Effective HTML](wiki/entries/effective-html.md) — 8 个自包含 HTML 产物技能：线框 / 原型 / 一页纸 / 图解（4,194★，MIT）
- [scroll-world](wiki/entries/scroll-world.md) — 滚动穿越 3D 世界落地页（生成镜头链 + scrub 引擎，11,029★；需付费视频 API，与 scroll-craft 互补）
- [line-art-animation](wiki/entries/line-art-animation.md) — SVG 线描动画 skill + 无依赖 TypeScript 库（920★，MIT）
- [rossark-motion-skill](wiki/entries/rossark-motion-skill.md) — 把手绘/SVG 做成 60 fps 活的动画，模板面向 React Native 与 SwiftUI（rossark0/rossark-motion-skill，1,015★，MIT；仓最近推送停在 2026-10-22）
- [Spine Animation AI](wiki/entries/spine-animation-ai.md) — 从角色素材自动绑定并生成 Spine 2D 骨骼动画（786★，PolyForm Noncommercial，商用需另授权）
- [MengTo Skills](wiki/entries/mengto-skills.md) — Design+Code 作者的设计师/前端技能包，约 177 个 SKILL.md；本窗点名 html-demo（7,671★，MIT）
- [flawless-ui-ux](wiki/entries/flawless-ui-ux.md) — 按产品语境做网页/手机/桌面界面，并带本地检查 CLI（248★，MIT）
- [hairline](wiki/entries/hairline.md) — 等距单线插画：按想法生成或从 SVG 领养，交出自包含 HTML（4,015★，MIT）
- [Diorama（educlopez）](wiki/entries/educlopez-diorama.md) — 描述一个地方，得到一份离线 HTML 等距动画插画；SVG / Three.js 微缩 / 像素 / 硬抖动四套技能（41★，MIT；与 sloemo01/diorama 不是同一仓）
- [LofiBot Design](wiki/entries/lofibot-design.md) — Q 版反应 GIF、像素头像和品牌横幅三件套（1★，MIT；示例角色图不可当商用素材）
- [tufte-data-viz](wiki/entries/tufte-data-viz.md) — 22 条 Tufte + 屏幕规则，让 agent 出的图去掉网格线和图例、标题直接说结论（252★，MIT）

### 工程 / 交付 / Meta
- [Next-Gen Claude Skills](wiki/entries/next-gen-claude-skills.md) — 9 大领域 43 个开源工程师工作流 Claude Skills（MIT，支持 `--core` 按需安装）
- [skill-gate](wiki/entries/skill-gate.md) — 零依赖 Skill 安装闸门 CLI：安装前扫描 Prompt 注入、密钥外传、Token 成本与触发冲突（MIT）
- [Stanford SNAP Skills](wiki/entries/snap-skills.md) — 斯坦福 SNAP 实验室科研技能集（引用核查、论文写作与演示文稿生成）
- [Retraction Watch Research Skill](wiki/entries/retraction-watch-research.md) — 基于真实撤稿数据库的学术参考文献批量审计技能与 MCP（MIT）
- [FPGA-Agent](wiki/entries/fpga-agent.md) — 10 个 AMD Vivado/Vitis FPGA 工程技能（HLS/RTL 验证/约束/时序收敛）+ Agentic-DSE 多智能体搜索（Shinei-Nouzen-Arch/FPGA-Agent）
- [Thulite OSS Agent Skills](wiki/entries/thulite-skills.md) — 6 个零依赖 Rust 安全与验证工具技能，覆盖 MCP 代理审计、权限漂移、常量时间与 GHA 追踪（thulite-ai/skills）
- [xqcstack](wiki/entries/xqcstack.md) — 7 个多 Agent 并行编排、盲测 PK 与试玩评审技能（lucifertrj/xqcstack）
- [Skill Seekers](wiki/entries/skill-seekers.md) — 把文档站、GitHub 仓库和 PDF 整理成以 SKILL.md 为入口的可复用技能，自动检测多来源冲突（15,523★，MIT）
- [text-to-cad](wiki/entries/text-to-cad.md) — AI 设计实体产品：CAD 零件与装配、工程图、FEA、3D 打印与 KiCad PCB，共 9 个技能（28,943★，MIT）
- [muse-skill-fusion / 百炼](wiki/entries/muse-skill-fusion.md) — 技能与工具的合并升级门：隔离对照、机器门验证严格更好才替换，否则回滚（Jonnyhlkw/muse-skill-fusion，16★，MIT）
- [Skill Vetting Kit](wiki/entries/skill-vetting-kit.md) — 安装第三方技能前的人工审查方法与清单，建议用 tarball 而非 git clone（dcgu2004/skill-vetting-kit，MIT）
- [Prompt and Agent Engineering](wiki/entries/prompt-and-agent-engineering.md) — 免费多语种教材 + 16 个编码 agent 工程技能，test-audit 检查测试能否抓住缺陷（O2eg/prompt-and-agent-engineering，864★，Apache-2.0）
- [cnp-review](wiki/entries/cnp-review.md) — 13 个只读审查技能：合并前找 bug / 安全漏洞 / 弱测试，每条给触发输入（MIT）
- [Web Quality Skills（Addy Osmani）](wiki/entries/web-quality-skills.md) — 6 个技能按 Lighthouse / Core Web Vitals 审计并优化性能、无障碍与 SEO（addyosmani/web-quality-skills，3,290★，MIT）
- [pstack（Claude Code 等移植版）](wiki/entries/pstack-claude.md) — Plan、Delegate、Verify 工程技能栈，移植到 Claude Code、Codex 等环境（michael-denyer/pstack-claude，5,601★，MIT）
- [Well Architected](wiki/entries/well-architected.md) — 企业 / 关键系统工程框架：137 个技能、确定性检查、护栏与 CLI（DrHazemAli/well-architected，92★，MIT）
- [Core Agent Skills](wiki/entries/core-agent-skills.md) — 32 个精选、互不重叠的编码 agent 技能（adarsh0044321/core-agent-skills，19★，MIT）
- [translated-ticket-check](wiki/entries/translated-ticket-check.md) — 外语客服工单先对照原文核对翻译和否定词，再起草回复（作者帖内贴出全文 SKILL.md，未见仓库）
- [API Anything](wiki/entries/api-anything.md) — 从网站自身前端学一次读取方式，给没有 API 的网站提供 MCP / CLI 可调的 JSON 接口（goodnight000/api-anything，4,457★，MIT）
- [code-cross-review](wiki/entries/code-cross-review.md) — 每轮 3 个全新子代理从固定 BASE 冷审全部 diff，有证据的单个缺陷即阻塞，直到 3/3 通过（作者回复贴出全文 SKILL.md，未见仓库）
- [muse-skill-scout](wiki/entries/muse-skill-scout.md) — 在 X 上找口碑技能仓库，核对 GitHub 星数、更新和 SKILL.md 风险，只出排序清单不代装（HUANG-J-J/muse-skill-scout，28★，MIT）
- [Embedded-programming（embed）](wiki/entries/embedded-programming.md) — STM32 固件：SPL/HAL × 裸机/FreeRTOS 四轨生成，附引脚分配表、接线表与 validator 静态检查（wdcjx/Embedded-programming，85★，MIT）
- [PCB Skills](wiki/entries/pcb-skills.md) — 按布局、分地回流、走线、高速差分铁律审查 PCB 截图 / 工程，分级报告并可输出 DRC 规则（dennishuang85/pcb-skills，24★，MIT）
- [AutoHarness](wiki/entries/autoharness.md) — Claude Code 插件：从真实会话自动蒸馏 SKILL.md，同场景合并、不用就归档，只动自己写的 skill（tigerless-labs/autoharness，约 1.05 万★，MIT）
- [Muse 主动学习 Skill](wiki/entries/muse-active-learning.md) — Muse 卡住时先查记忆，没有再按需去官方文档 / GitHub 找方法，经用户确认后使用，满意才记录；同一方法用满 5 次且改进 2 次才提议升级成独立 skill（shuo4476-ship-it/muse-active-learning，304★，MIT）
- [Inference Optimization Playbook](wiki/entries/inference-optimization-playbook.md) — 本地大 MoE 推理提速：情况卡定位 → 按标签查 148 条实测假设账本（1–4 张 3090，含负面结果）（alesha-pro/inference-optimization-playbook，163★，MIT）
- [free-model-rotation](wiki/entries/free-model-rotation.md) — 免费大模型路由运维：钉死第 1–3 顺位、禁止网关 auto、每周 3 个小任务基准、连续两周失败才降级、月度调查新免费模型（tadshino/free-model-rotation-skill-for-ai-agents，46★，MIT）
- [Agent Skills for Context Engineering](wiki/entries/agent-skills-context-engineering.md) — 上下文退化 / 压缩交接 / 多 agent / 记忆 / 评测 / harness 等 20+ 技能，Claude Code 插件市场一键装（muratcankoylan，约 18.5k★，MIT）
- [wifi-optimizer](wiki/entries/wifi-optimizer.md) — macOS / Windows Wi-Fi 深度排查：只读诊断优先、分段排查、看长尾延迟、最小改动后同口径复测（zemul/wifi-optimizer，138★，MIT）
- [QA Skills](wiki/entries/qa-skills.md) — 50 个测试与 QA 自动化技能：Playwright / Cypress、API、CI、无障碍、视觉回归，可按名单装（petrkindlmann/qa-skills，327★，MIT）
- [drawio-skill](wiki/entries/drawio-skill.md) — 把自然语言、代码、IaC 和 API schema 做成可编辑的 `.drawio` 架构图，可增量同步并在 CI 做架构测试（Agents365-ai/drawio-skill，11,152★，MIT；原生导出需 draw.io CLI ≥ 30）
- [户型图设计器 Skill（house-plan-designer）](wiki/entries/house-plan-designer.md) — 一张户型图或 CAD 图纸还原成单文件 HTML 装修设计器：2D 布置、3D 漫游、家具、水电管线自动排布、报价与 DXF 导出（ZWD11/house-plan-designer，1,106★，MIT）
- [Architectural Concept Design](wiki/entries/architectural-concept-design.md) — 任务书写成 design.json，引擎校验流线/门扇/面积后再出 DXF/PDF 和 3D 模型（Mhrnqaruni/ai-agent-skill-architectural-concept-design，107★，MIT；仓最近推送停在 2026-11-08，不是施工图）
- [contributor-magnet](wiki/entries/contributor-magnet.md) — 十个技能给仓库打贡献友好度分数，并补文档、good first issues 和维护机器人（Priyanshu-byte-coder/contributor-magnet，58★，MIT）
- [agent-scrub](wiki/entries/agent-scrub.md) — 离线扫描并在确认后脱敏本机 coding agent 日志里的密钥（rm-rf-enjoyer163/agent-scrub，0★，MIT；脱敏不能代替轮换密钥）
- [governance-kit](wiki/entries/governance-kit.md) — 对照欧盟 AI 法案做快速透视，不是法律意见（MartinZ17/governance-kit，0★，Apache-2.0；目前只有第一支 x-ray 技能）
- [n8n Skills](wiki/entries/n8n-skills.md) — 14 个技能教 agent 写对 n8n 表达式、用 n8n-mcp、修校验错误并部署自托管（6,749★，MIT；需先装 n8n-mcp）
- [Bambu Studio AI](wiki/entries/bambu-studio-ai.md) — 为 Bambu Lab 找模型、做参数化零件和可打印检查，按 Print 的是你自己（300★，MIT）
- [Abaqus AI Skills](wiki/entries/abaqus-ai-skills.md) — 用 Abaqus Python 接口建模、提交、抽结果，引用数字前要过手算/平衡检查（16★，MIT；需本机授权的 Abaqus）
- [dzhng/skills](wiki/entries/dzhng-skills.md) — 探索、写规格、无人值守实现再策展的约 38 个跨项目技能（1,523★，MIT）
- [oh-my-agent](wiki/entries/oh-my-agent.md) — 按任务装 QA / 设计 / 调试技能，或拉起规划-开发-审查团队（1,481★，MIT；本窗来自盘点帖）
- [SivaLabs Agent Skills](wiki/entries/sivalabs-agent-skills.md) — Spring Boot / Modulith / jSpecify / Java 审查等技能包（196★，MIT；与 Modern Java Guidance 互补）
- [OmniSolidWorks Skill](wiki/entries/omnisolidworks-skill.md) — 证据驱动的本机 SolidWorks 零件/装配/爆炸视图/工程图，Windows 实测（28★，MIT；第一方介绍帖约 310 赞）
- [Eagerworks Skills](wiki/entries/eagerworks-skills.md) — 写 PR、代码审查、交接、架构决策等 10 个工程流程技能（18★，MIT）
- [BeanStack](wiki/entries/beanstack.md) — 对齐需求、写规格、先写红灯测试再分派并验收（1★，MIT）
- [dm-scan](wiki/entries/dm-scan.md) — 排查 Solana Direct Mapping 升级是否会打崩程序（0★，Apache-2.0/MIT；扫描不能代替测试）
- [fab-asset-prep](wiki/entries/fab-asset-prep.md) — 在 Blender 里把 AI 三维模型修成可上 Fab 的校验包（0★，MIT；本窗新发布）
- [fuck-u-code-analysis](wiki/entries/fuck-u-code-analysis.md) — 提交前跑屎山体检，按 11 项指标给重构建议
- [gstack（Garry Tan）](wiki/entries/gstack.md) — review / QA / shipping
- [100x Engineer Skill](wiki/entries/100x-engineer-skill.md) — 把活拆成可验证小块，形式化检查后再让第二个模型审，输出带证据的报告（1,889★，MIT，beta；需 Node 22+，安装走 pinned release）
- [pstack `/statechart`](wiki/entries/pstack-statechart.md) — TLA+ 状态图找 bug
- [next-bundle-optimizer](wiki/entries/next-bundle-optimizer.md) — Next.js 官方捆包优化
- [nuxt-explicit-imports（Anthony Fu）](wiki/entries/nuxt-explicit-imports.md) — Nuxt 4 自动导入迁到显式 import：warn → 分目录迁移自检 → strict（新建仓，6★，MIT）
- [App Store Connect CLI Skills（asc）](wiki/entries/app-store-connect-cli-skills.md) — TestFlight / 元数据 / 提交审核等约 25 个发版 skill
- [app-store-compliance](wiki/entries/app-store-compliance.md) — App Store / Google Play 拒审预检与提交前 hook（4,170★，OpenRoots ORA 2.3，装前先看许可；与 cleared-for-takeoff 互补）
- [llm-council](wiki/entries/llm-council-skill.md) — 五个视角不同的顾问匿名互评后再给结论（Karpathy LLM Council；1,065★；仓库较久未更新且未标许可证）
- [Webcrawl Anything](wiki/entries/webcrawl-anything.md) — 本地免 Key 抓取 / 8 个 agent skills + CLI/MCP
- [Graphify](wiki/entries/graphify.md) — 本地 AST 知识图谱 CLI
- [skill-diet](wiki/entries/skill-diet.md) — 给臃肿 Skill 减重（token ↓）
- [planning-with-files](wiki/entries/planning-with-files.md) — 计划/发现/进度落盘，`/clear` 后仍可续上（28.2k★，MIT）
- [ICM Architect](wiki/entries/icm-architect.md) — 用编号文件夹和 Markdown 状态代替多智能体编排代码（RinDig/icm-architect，约 6.3k★，MIT；shields 显示最近提交约 2026-10）
- [Sno Station Skills](wiki/entries/sno-station-skills.md) — 换模型审查、配额耗尽前交接、用真实运行证明做完；完整能力需配套工作站（sno-ai/sno-station-skills，876★，Apache-2.0）
- [PM Skills](wiki/entries/pm-skills.md) — 72 个产品决策技能 / 9 个插件（28.3k★，MIT）；与已收录的 [product-engineering](wiki/entries/product-engineering.md) 配套
- [Agentic Production Skills](wiki/entries/agentic-production-skills.md) — 12 个生产门禁（审计、检查点、输入防火墙、影子评估）+ 零依赖参考实现
- [project-health](wiki/entries/project-health.md) — 上线/交接前证据驱动审计，输出带 file:line 的 P0–P3 清单（1★，PolyForm Noncommercial，商用需另授权）
- [a11y-loop](wiki/entries/a11y-loop.md) — 先按无障碍写 UI，再在真浏览器里审计（MIT，npm + 评测）
- [Joggernaut](wiki/entries/joggernaut.md) — 诊断 GitHub Actions 上 PR 在等什么，确认后再改，并用前后 run / JUnit 验收（60★，MIT）
- [Godot Agent Skills（EL4CTEO）](wiki/entries/godot-skills.md) — Godot 4.7 的 27 个技能，查本机 API 并用编译/导出验收（51★，MIT；与 godot-agent 互补）
- [SoundKit](wiki/entries/soundkit.md) — 给 Remotion 成片加带命中点的音效/床垫，也可 `npx skills add soundza/soundkit`（16★；代码 MIT，随附音频 CC0；搜完整曲库需 API key）
- [sfx-skill](wiki/entries/sfx-skill.md) — 用合成 + CC0 采音做游戏音效，不走音频生成模型（42★，MIT）
- [grok-export-tool](wiki/entries/grok-export-tool.md) — 本地导出自己的 Grok Bot 与对话，附 MCP 和 skill（无 API key）
- [better-skill](wiki/entries/better-skill.md) — 技能体检 / 打分 / 选型标准
- [达尔文.skill 3.0](wiki/entries/darwin-skill.md) — 盲评实跑产出，只保留真有增益的 SKILL.md 改动（~6916★）
- [Superpowers (obra)](wiki/entries/superpowers.md) — brainstorming + TDD 交付流
- [ECC](wiki/entries/ecc.md) — Agent 工程系统：约 327 个 skill、72 个 agent、hooks / memory / AgentShield（约 305k★，MIT）
- [CLI-Anything](wiki/entries/cli-anything.md) — 把 GIMP / Blender / Obsidian 等软件变成 Agent 可调用的 CLI，并可用 skill 生成新 harness（约 60.0k★，Apache-2.0；港大 HKUDS）
- [i-have-adhd](wiki/entries/i-have-adhd.md) — 先给答案和编号步骤，别把结论埋进客套（61,966★，MIT）
- [finetune-inkling-2-small](wiki/entries/finetune-inkling-2-small.md) — 在 Tinker 上微调 Inkling 2 Small 的完整配方，付费步骤前会停（18★，MIT）
- [finetune-inkling-2-mini](wiki/entries/finetune-inkling-2-mini.md) — 同一作者的 Inkling 2 Mini（26B-A3B）微调与导出配方（13★，MIT；Tinker 训练需付费）
- [gh-smart-clone](wiki/entries/gh-smart-clone.md) — GitHub CLI 扩展 + 技能：按第一方 / 上游 / 贡献克隆整理 agent 的本地仓库（13★，MIT）
- [roblox-dev-skill](wiki/entries/roblox-dev-skill.md) — 按已核对的 Studio / Luau 版本写 Roblox，附 14 篇参考（101★，MIT）
- [roblox-in-this-town](wiki/entries/roblox-in-this-town.md) — 用 Claude 驱动 Roblox Studio 做「In this town, ...」竖屏故事短片，不走 AI 视频生成（laSenu/roblox-in-this-town，90★，MIT）
- [mcu-skills](wiki/entries/mcu-skills.md) — STM32 / ESP32 / RP2040 等开发板固件技能：引脚、时钟、烧录，一块板一个 SKILL.md（29★，MIT）
- [STM32 AutoDebug Universal Kit](wiki/entries/stm32-autodebug.md) — Windows 上让 agent 闭环编译、SWD 烧录、串口验收并把崩溃定位到源码行（TaoCosmo-Dev/STM32_AutoDebug_Universal_Kit，73★，MIT；本窗介绍帖 194 赞 / 172 收藏）
- [open-robotics-plugin](wiki/entries/open-robotics-plugin.md) — 把 DeepMind 机器人技能装进 10 种编码代理；社区改编，真机技能带 ⚠（144★，Apache-2.0）
- [Robotics Agent Skills](wiki/entries/robotics-agent-skills.md) — 17 个 ROS / 感知 / MuJoCo / Isaac Sim / LeRobot 技能，另有实验性仿真闭环 harness（arpitg1304/robotics-agent-skills，441★，Apache-2.0；与 open-robotics-plugin 不是同一包）
- [ruby-memsafety-exposure](wiki/entries/ruby-memsafety-exposure.md) — 升级前只读审查 Rails/Sinatra 是否暴露于 2026-11-18 Ruby 内存安全修复（与官方公告同日发布；0★，未标许可证）
- [founder-skill](wiki/entries/founder-skill.md) — 创业压力测试包
- [Addy Osmani Agent Skills](wiki/entries/addyosmani-agent-skills.md) · [Matt Pocock Skills](wiki/entries/mattpocock-skills.md)
- [CCPM](wiki/entries/ccpm.md) — PRD → Issues → 并行 agents
- [CodexQA](wiki/entries/codexqa.md) — 合入前本地验证包
- [Agent Skills 开放标准 / skills-ref](wiki/entries/agentskills-spec.md) — agentskills.io 规范 + 参考校验 CLI（27,330★；skills-ref 声明仅供演示）
- [VoltAgent Awesome Agent Skills](wiki/entries/voltagent-awesome-agent-skills.md) — 人工精选 1,497+ 官方/社区技能目录（约 37.3k★，MIT；与 Agentic Awesome Skills 互补，装前仍需审阅上游）
- [SkillNet](wiki/entries/skillnet.md) — 技能发现 / 安装 / 评估 / 路由基础设施，附 Python SDK 与论文（1,460★，MIT；与 VoltAgent 精选目录互补，装来的上游 skill 仍需审阅）
- [skill-distill](wiki/entries/skill-distill.md) — 把一次成功的编码会话蒸馏成开源权重模型可复现的技能，循环对照验收（714★，MIT）
- [skill-guard](wiki/entries/skill-guard.md) · [SkillSpector](wiki/entries/skillspector.md) · [aig-skill-scan](wiki/entries/aig-skill-scan.md) · [agnix](wiki/entries/agnix.md) · [Skill Lens](wiki/entries/skill-lens.md) · [Ratchet](wiki/entries/ratchet.md) — 安装卫生 / 信任门；agnix 做 SKILL.md / CLAUDE.md 等配置 lint + autofix（~484★）；Skill Lens 查本机哪一份 SKILL.md 真正生效（2★，MIT）；Ratchet 把能检查的规则编成工具调用前钩子（147★，MIT）
- [Skillland Skills](wiki/entries/skillland-skills.md) — 按官方规范给 SKILL.md 打分、自动修到 A，并按问答建新技能（161★，MIT；另有校验 CLI 与 GitHub Action）
- [Antigravity Skill Vault](wiki/entries/antigravity-skills.md) — 307 个社区技能，用 CLI 按名字/标签/精选包安装，避免一次全装（rmyndharis/antigravity-skills，2,196★，MIT；不是 Google 官方包）
- [Awesome Muse Skills](wiki/entries/awesome-muse-skills.md) — Muse 社区技能目录，README 计 2,648 个（899 原创 + 1,749 导入）（aicodedecode/awesome-muse-skills，145★，MIT；导入技能装前要审）
- [Skills Hub](wiki/entries/skills-hub.md) — 一次安装技能，再同步到多家编码助手的桌面管理器，带可加载的 manage-skills-hub（1,900★，MIT；不是领域配方）
- [vibe-shield](wiki/entries/vibe-shield.md) — AI 生成应用的静态安全扫描（含 MCP/Skill 投毒）
- [ghost-qa](wiki/entries/ghost-qa.md) — 前端交稿前的无头浏览器闭环 QA
- [Jam Skills](wiki/entries/jam-skills.md) — 把 jam.dev 录屏（含控制台/网络/操作）交给 agent 修 bug、写 e2e 或录回证（13★，MIT；多数技能需免费 Jam 账号）
- [skill-sync](wiki/entries/skill-sync.md) — 一份技能源，软链同步到本机多个 agent
- [SkillEvaluator（NVIDIA）](wiki/entries/nvidia-skillevaluator.md) · [APM（Microsoft）](wiki/entries/microsoft-apm.md) — 技能有无增益的 A/B 实测 + CI 门禁；apm.yml 清单与锁文件可复现安装
- [Elephant-Goldfish Model（Google）](wiki/entries/elephant-goldfish-model.md) — 带上下文起草规格，无记忆子 agent 评审
- [Anthropic-Cybersecurity-Skills](wiki/entries/anthropic-cybersecurity-skills.md) — 817 安全技能包（授权场景）
- [AI Research Skills Library](wiki/entries/ai-research-skills.md) — 98 个 AI 研究工程技能（训练 → 论文）
- [Product Engineering](wiki/entries/product-engineering.md) — 从选题到上线的 45 个技能、6 个插件包（MIT，~608★）
- [rederive](wiki/entries/rederive.md) — 苏格拉底式重推设计，逼你自己想出代码库方案（~838★，MIT）
- [learn-from-materials](wiki/entries/learn-from-materials.md) — 把 PDF/书变成可追溯知识库与测验页，区分原文与推断
- [video-to-skill](wiki/entries/video-to-skill.md) — 本地看教程视频（解说+画面）并验证步骤，装成可复用 skill
- [bookleme（读了么）](wiki/entries/bookleme.md) — 把书编译成可校验的知识包 + 行为技能，带忠实度指标和版权硬门（268★，MIT；与 book-to-skill 互补）
- [commerce-agent-skills](wiki/entries/commerce-agent-skills.md) — 29 个电商技能，带评测 fixtures
- [tinker-ai-skill](wiki/entries/tinker-ai-skill.md) — 用自己的 Claude Code/Codex 会话在 Tinker 上微调并导出本机 GGUF
- [/optimize](wiki/entries/optimize-skill.md) — 31 项性能体检：先测量、安全修复、再对比
- [SwiftUI Pro（Paul Hudson）](wiki/entries/swiftui-pro.md) — 专治 LLM 写 SwiftUI 的废弃 API / 无障碍 / 性能错误 (~6.5k★)
- [Mobile Agent Skills](wiki/entries/mobile-agent-skills.md) — Android / iOS / Flutter 等 10 个工程技能 + 多 agent 安装脚本（本窗新发布，0★，MIT；与 iOS Agent Skill / Compose Skill 互补）
- [iOS Agent Skill](wiki/entries/ios-agent-skill.md) — 给编码 agent 本机 Apple 参考、SwiftUI 脚手架和模拟器构建验收（42★，MIT；与 SwiftUI Pro 互补）
- [Best-in-Class iOS Skill](wiki/entries/best-in-class-ios-skill.md) — 按用户要完成的任务审/做 SwiftUI 与 UIKit 流程，附七份参考（0★，MIT；与 iOS Agent Skill 互补，不是官方书配套包）
- [Argent（Software Mansion 官方）](wiki/entries/argent.md) — MCP / CLI / 约 19 个技能，驱动 iOS/Android 模拟器与真机、电视和 Mac 应用（3,257★；源码 Apache-2.0，含专有二进制）
- [Modern Java Guidance](wiki/entries/modern-java-guidance.md) — 拦 Java 8 / Boot 2.x 旧写法，版本感知 CLI + PostToolUse 钩子（对标 modern-web-guidance；新建仓，5★，MIT）
- [inference-optimisation](wiki/entries/inference-optimisation-skill.md) — 本地 LLM decode/prefill/投机解码爬坡：先算上限再交错 A/B（914★，MIT）
- [rust-anything](wiki/entries/rust-anything.md) — 把 TS/Python/Go/Java 等一块块迁到 Rust，先给原程序录像再对照（2,386★，MIT）
- [ohmyrust](wiki/entries/ohmyrust.md) — Rust 编码 agent 的技能 + 零依赖 CLI：先体检包装器冲突，再脚手架和门禁（agnogad/ohmyrust，39★，MIT；与 rust-anything 互补）
- [fast-anything](wiki/entries/fast-anything.md) — 只把最慢的约 5% 热点纯函数迁到 Rust，并用录制调用做对照（3,425★，MIT；与 rust-anything 互补）
- [safe-anything](wiki/entries/safe-anything.md) — 扫描代码漏洞、密钥、CVE 依赖和不安全的 MCP/skill 配置（567★，MIT）
- [quantum-safe](wiki/entries/quantum-safe.md) — 盘点后再把密钥交换/签名迁到混合 ML-KEM 与 ML-DSA，并做测试和 TLS 检查（DrCintas/quantum-safe，39★，MIT；与 Factory / Certora 的 PQC 技能互补，不是认证）
- [Grim Prompter](wiki/entries/grim-prompter.md) — 对着仓库做可追溯威胁建模：36 套架构工作流 + 证据报告（538★，MIT）
- [repo-doctor](wiki/entries/repo-doctor.md) — 审计仓库并只修能证明的问题，跑项目自己的测试/构建复验，默认交分支 + PR（MIT）

### 营销 / 增长
- [Free Claude Code Skills for Ecom Ads](wiki/entries/free-claude-code-skills-ecom-ads.md) — 8 个 DTC 电商广告创意技能：竞品脚本改写、逐帧拆解、UGC 脚本与 Meta 周复盘（mikefutia/free-claude-code-skills）
- [Cut the Slop](wiki/entries/cut-the-slop.md) — 50 条规则去 AI 腔写作与润色技能，保留事实与作者原声（csehammad/cut-the-slop）
- [x-hook-architect](wiki/entries/x-hook-architect.md) — 诊断 X 草稿最合适的格式，并打磨开头一两行钩子，附 233 条钩子研究库（1★）
- [YouTube Research Skills（TubeLab）](wiki/entries/youtube-research-skills.md) — 18 个 YouTube 选题、频道拆解、标题封面与变现研究技能，依赖 TubeLab MCP 数据（TubeLabHQ/youtube-research-skills，1,527★，MIT）
- [Sophon](wiki/entries/sophon.md) — 给一个产品 URL，按定位、增长、商业化、体验、技术五维出逐条带证据的拆解报告（ai798-Lab/sophon，2★，MIT）
- [Dark Social Attribution](wiki/entries/dark-social-attribution.md) — 用内容事件和流量时间序列还原 UTM 漏掉的社交流量、品牌搜索提升与转化滞后，标准库脚本（sarwarner/dark-social-attribution，172★，公有领域）
- [x-agent-skill](wiki/entries/x-agent-skill.md) — 11 个技能起草 X 帖/评论/简介和周计划，发帖需你批准（Jakeschincariol/x-agent-skill，134★，MIT；仓最近推送停在 2026-09-29。与 X导师.skill、x-post-reader 互补）
- [Restaurant AI Skills](wiki/entries/restaurant-ai-skills.md) — 菜单贡献、预订、评价回复、no-show 等 13 个餐厅技能，MIT 且不绑订阅（286★）
- [活人感写作（human-writing）](wiki/entries/human-writing.md) — 中文长文先过材料关再去模型腔，与 khazix-skills 不是同一仓（4,805★，MIT）
- [赛博小晚 3.0](wiki/entries/cyber-xiaowan.md) — Personal Agent 的思考与决策主脑，不自带发帖脚本（391★；根目录未见 LICENSE）
- [Social Media Research Skills](wiki/entries/social-media-research-skills.md) — 爆款/评论/广告库/趋势调研（7,979★，MIT；需 ScrapeCreators API，以 README 平台列表为准）
- [Social Media Skills](wiki/entries/social-media-skills.md) — 106 个社媒策划/文案/增长技能（social-media-skills/skills，477★，MIT；与上一行调研包不是同一仓，不要默认全装；仓最近推送停在 2026-10-15）
- [Cross-Border E-Commerce AI Skills](wiki/entries/ecommerce-ai-skills.md) — 跨境运营知识库 + 9 个技能，缺数据不编销量，改店铺需人工审批（kangise/ecommerce-ai-skills，128★，CC0；与店铺工程包 commerce-agent-skills 不是同一回事）
- [last30days-cn](wiki/entries/last30days-skill-cn.md) — 微博/小红书/B 站/知乎等中文平台近 30 天讨论与全网热榜（2,245★，MIT；last30days 的中文本土化 fork）
- [Seed Skill](wiki/entries/seed-skill.md) — 11 个种子轮技能：竞品、投资人、计划/路演、条款与跟进（261★，MIT；外联需批准）
- [Marketing Skills（coreyhaines31）](wiki/entries/marketingskills.md) — CRO / 文案 / SEO / 客户研究 (~58.8k★)
- [Boring Marketing Skills](wiki/entries/boring-marketing-skills.md) — 32 个技能：先 start-here 写品牌档案，再做本地获客 / SEO / 广告（565★，MIT；与 coreyhaines31 那套不是同一库）
- [marketing-skill-hub](wiki/entries/marketing-skill-hub.md) — 出海投放 / UGC / 开发信
- [Apify Agent Skills](wiki/entries/apify-agent-skills.md) — 官方抓取 / Actor 技能
- [SEO Prompt Master](wiki/entries/seo-prompt-master.md) — 技术 SEO / GEO 审计：零依赖 CLI + skill + 带出处知识库（591★，MIT）
- [SEO Skills（Illyism）](wiki/entries/seo-skills.md) — 30 个可落地 SEO 工作流，产出是可合并的 PR / 仓库改动（1,912★，README 标 MIT）
- [Instagram Agent Skill](wiki/entries/instagram-agent-skill.md) — 13 个 Instagram 运营技能：钩子打分、对标、文案与去 AI 腔，默认不代发（7,116★，MIT；与 YouTube Agent Skill 为同一作者姊妹包）
- [AI Visibility Audit](wiki/entries/ai-visibility-audit.md) — 查本地服务商在 ChatGPT 等回答里好不好找，并给出五条带证据的下一步（1★，MIT；回答测试是近似）
- [OpenAEO](wiki/entries/openaeo.md) — 查产品在 ChatGPT 等回答里会不会被推荐，并给出带证据的修复清单（151★，MIT；技能免密钥，正文会为 Jam 导流）
- [jev-seo](wiki/entries/jev-seo.md) — 从一个首页 URL 做现场 SEO 审计，出 PDF/XLSX/Markdown（AgriciDaniel/jev-seo，1,082★，MIT；仓最近推送停在 2026-09-22）
- [Jason Zhu GEO/SEO Skills](wiki/entries/jasonzhu-geo-seo-skills.md) — 知识图谱实体缺口、多引擎 AEO 月榜、GSC/GA4 AI 流量与图片剪枝等 10 套 MIT 配方（介绍帖点名 4 套；与 OpenAEO 互补）

### 视频 / 成片
- [cartoon-shorts-kit](wiki/entries/cartoon-shorts-kit.md) — Three.js + Remotion 竖屏 2D 纸片×3D 绘景动画短片套件，带自动 PASS/FAIL 质检器（WinkLore/cartoon-shorts-kit，MIT）
- [UE-VFX-Skill](wiki/entries/ue-vfx-skill.md) — UE5 Niagara 特效制作技能集：参考视频复刻、原画转动作规格与母材质参数索引（DaxingVFX/UE-VFX-Skill，MIT）
- [Viral Shorts Kit（Flowith）](wiki/entries/viral-shorts-kit.md) — 5 种不露脸 Shorts 格式的 agent 技能、提示词与渲染代码（11★）
- [muse-video-replica](wiki/entries/muse-video-replica.md) — 先用 ffprobe / ffmpeg 量数、网格读构图，再把参考短视频拆成 Muse Video 复刻提示词包（9★，MIT）
- [native-subtitle-quote-image](wiki/entries/native-subtitle-quote-image.md) — 视频 → 台词定位、精确取帧、拼成 3:4 字幕金句长图并逐张质检，原生字幕与脚本字幕两种模式分开（chengyi-ai/native-subtitle-quote-image，3,052★，MIT）
- [Popost](wiki/entries/popost.md) — 贴一个社媒链接，沿用爆款视频或图文的风格、钩子和节奏换成自己的内容，产出可编辑工程（PopostAI/popost，3,007★）
- [reav](wiki/entries/reav.md) — 带时间码证据拆解任意视频的 hook、节奏、剪辑、运镜与声音，并写出复刻配方（kunchenguid/reav，298★，MIT）
- [motionforge](wiki/entries/motionforge.md) — 编码 agent 写稿、对齐配音、搭 2D/3D 场景并渲染自检的动态设计视频技能包（aykutucesai/motionforge，310★，MIT）
- [banana3-25d-parallax](wiki/entries/banana3-25d-parallax.md) — 一张平面图 → Nano Banana 3 原生 RGBA 拆层 → 60fps 2.5D 视差短视频（maobao-ai/banana3-25d-parallax，约 1.2k★，MIT）
- [motionmaxxing](wiki/entries/motionmaxxing.md) — 按专业动效标准导演、制作动态图形短片，并用脚本门禁自审渲染结果（Tejashmakwana/motionmaxxing，2,240★，Apache-2.0）
- [Claude Animation Skills](wiki/entries/claude-animation-skills.md) — 16 个风格技能，一句描述在本机渲染竖屏动画（artemnovitckii/claude-animation-skills，2,756★，MIT）
- [cinetic](wiki/entries/cinetic.md) — 让编码 agent 以导演方式用 Remotion 做发布片和动态设计（Leonxlnx/cinetic，1,874★，MIT）
- [Pixel2Motion](wiki/entries/pixel2motion.md) — 位图 logo → 简洁 SVG → SVG logo 动画 → 交互式 HTML 演示（nolangz/pixel2motion，2,800★，MIT）
- [Oil Motion](wiki/entries/oil-motion.md) — 跟随滚动、鼠标、拖动、触摸的网页交互动画（oil-oil/oil-motion，3,347★，MIT）
- [C++ 3D Styles](wiki/entries/cpp-3d-styles.md) — 630 种 C++ 代码 3D 动画风格库 + Code to Video 技能（petergpt/cpp-3d-styles，1,671★，MIT）
- [Math-To-Manim](wiki/entries/math-to-manim.md) — 论文 / 数学问题 → 经校验的 3D Manim 与 Blender 数学影片（HarleyCoops/Math-To-Manim，3,246★，MIT）
- [motion-graphics-2d](wiki/entries/motion-graphics-2d.md) — 用代码做 2D 动态图形：logo 揭示、角色绑定、光轨、Discord 循环图（YSFVoid/motion-graphics-2d，0★，MIT）
- [True Story Video](wiki/entries/true-story-video.md) — 一手史料 → 可核查的短纪录片，选题、脚本分镜、剪辑三阶段（EH-bitcoin/true-story-video，181★，MIT）
- [MOV2RIG](wiki/entries/mov2rig.md) — 1–4 人视频动捕，动作重定向到机器人或自定义角色，导出 MP4 或离线 HTML（dextune/mov2rig，95★，MIT）
- [CutWord 剪字](wiki/entries/cutword.md) — macOS 离线按文字剪口播：去静音、口头禅和重录废句，附 CLI 和 Agent Skill（wang-builds/cutword，13★，MIT）
- [GPT Code Video Skills](wiki/entries/gpt-code-video-skills.md) — 参考视频逆向拆解反推提示词、纯代码动画，并在 662 个视频技能中选型（zhenbai123/GPT-code-video-skills，518★，MIT）
- [金尘马 AI 视频剪辑](wiki/entries/jinchenma-ai-video-editing.md) — 中文口播原片按审定逐字稿本地粗剪，出纯字幕或暗黑科技风成片（jinchenma94/jinchenma-ai-video-editing，122★，MIT）
- [banana3-3d-poster](wiki/entries/banana3-3d-poster.md) — 一张平面图经 Nano Banana 3 拆层 + HyperFrames 渲染成 60fps 3D 空间字动态海报（maobao-ai/banana3-3d-poster，180★，MIT）
- [Explainer Video（kaomei）](wiki/entries/explainer-video.md) — 纯代码（Three.js / WebGL / Canvas）绘制讲解片与 3D 发布视频，100 个模板，本地渲染 1080p，零生成 API 成本（kaomei/explainer-video，122★，MIT；与同作者 Stickman Video Director 不是同一仓）
- [CINEMA DNA](wiki/entries/cinema-dna.md) — 剧情 / 参考图 → 电影静帧、三联 / 九镜分镜和全中文视频提示词，附离线 HTML 工作台（dacnay816y62-hub/cinema-dna-21x9x3，1,658★，未附许可证）
- [MyGo Render Skill](wiki/entries/mygo-render-skill.md) — 用 Go 程序 + MyGo render 插件在 GPU 上出视频 / 图片：7 模板 × 4 风格，先拼 contact sheet 检片（egoist/mygo-render-skill，9★，MIT）
- [喂鱼 AI 剪辑 Skills](wiki/entries/weiyu-vibevideo-skills.md) — 口播 / 直播切片成竖屏：钩子开头、按气口精剪、人后大字或圆窗关系图包装，分阶段闸门防跳步（249★，CC BY-NC-SA，禁止商用）
- [Manim Skill](wiki/entries/manim-skill.md) — 用 Manim Community Edition 0.22 做数学/算法讲解动画：先低质量检片再出片（awesome-skills/manim-skill，29★，MIT；仓最近推送停在 2026-10-30）
- [promo-teaser](wiki/entries/promo-teaser.md) — 用 1–10 段自己的素材剪五幕 60 fps 宣传片，并给出对点用的 cue sheet（designeraashish/skills，0★，MIT；需 ffmpeg）
- [anything2explainer](wiki/entries/anything2explainer.md) — 主题或论文做成黑底 MG 讲解片：调研出处、撰稿、TTS、Remotion 代码绘制并做 QC（Vincentwei1021/anything2explainer，3,918★，PolyForm Noncommercial，商用需授权；与 video-shotcraft / video-talkcraft 互补）
- [papercut-explainer](wiki/entries/papercut-explainer.md) — 九个技能 + Remotion 剪纸组件库，做 9:16 竖屏讲解短片（0xS4N4TG/papercut-explainer，282★，MIT）
- [velvet-cast](wiki/entries/velvet-cast.md) — 1 MB 无头 Rust 引擎，把录屏加成带弹簧变焦的 60 fps 演示片（rm-rf-enjoyer163/velvet-cast，2★，MIT；需 ffmpeg）
- [Cook](wiki/entries/cook.md) — 对照参考图/视频长时间迭代 3D 世界、代码渲染短片或界面，直到过你设的门槛；最终渲染需批准（Leonxlnx/cook，1,034★，MIT；仓最近推送停在 2026-10-31。与 Taste Skill、earshot 同一作者）
- [Muse Video Prompt Skill](wiki/entries/muse-video-prompt-skill.md) — Muse 内置视频的六段提示词、分段拼接和抽帧核对（441★，MIT；部分地区上游仍 403。与 LuoJiangYong 的策划技能不是同一条）
- [Code Animation Prompts](wiki/entries/code-animation-prompts.md) — 341 种代码动画风格提示词 + 196 张参考静帧 + 检索脚本，封装为 Claude Code / Codex 技能（XiaoyeCodes/code-animation-prompts，1,949★，自定义免费分享约定，禁止付费转售）
- [Muse UGC Skills](wiki/entries/muse-ugc-skills.md) — 用 Muse 做真人感 AI UGC 视频，7 步带教：台词脚本、定妆母图、分镜、首帧、生成审片、剪辑成片（Frio99/muse-ugc-skills，60★，MIT）
- [givemotion](wiki/entries/givemotion.md) — HTML + CSS + JS 写动效视频，虚拟时钟逐帧精确渲染；先做静态关键帧当海报判断，再按 brief 逐拍审片出 MP4（givemotion/givemotion，424★，MIT）
- [ReelCue](wiki/entries/reelcue.md) — 参考视频配乐：按参考片的音乐风格给自己的片子写原创配乐、对点音效并保留对白，本地 Python + FFmpeg（bmz404/ReelCue，198★，MIT；第三方采样另看授权）
- [Three.js Cinematic Skill](wiki/entries/threejs-cinematic-skill.md) — 一张参考图 → 像电影镜头拍出来的实时 three.js 场景 / 预告片，附 12 镜头示例全源码与逐帧校验（michaelheina/threejs-cinematic-skill-for-agents，233★，MIT；与 Moh4696/cinematic-skill 不是同一项目）
- [make-the-film](wiki/entries/make-the-film.md) — 一两句话让编码 agent 自写渲染器、在同一时钟上配乐做成短片，不走视频生成模型（247★，Apache-2.0）
- [hd-gif](wiki/entries/hd-gif.md) — 用 gifski 把录屏/片段做成适合发 X 的高清循环 GIF，自动压进 15 MB/5 MB（2★，MIT）
- [mp4-to-html-video](wiki/entries/mp4-to-html-video.md) — 把参考动效视频反编译成可逐帧渲染、可改文案的 HTML/Canvas（1★；仓内未见 LICENSE）
- [Lumina SFX](wiki/entries/lumina-sfx.md) — 本地 2,882 个可编辑音效与双耳定位，代码 MIT、音效库不可再包装成竞争性 skill（294★）
- [earshot](wiki/entries/earshot.md) — 用代码渲染 922 个音效设计，也可代 agent 听和补全缺失声音（6,168★，MIT；与 Lumina SFX / sfx-skill 互补）
- [/brag](wiki/entries/brag.md) — 把刚做完的项目做成带配乐和分享文案的发布短片；经典流程走 HyperFrames，也有不绑的 slim 版（23,035★，MIT）
- [paper-vinyl（唱片折纸）](wiki/entries/paper-vinyl.md) — 唱针落下后纸世界按节拍展开，渲染整机镜头 MP4（70★，MIT）
- [Papermorph](wiki/entries/papermorph.md) — 教材 / 故事 / 书做成有旁白的静态网页课、剪纸片或纪录片（2,267★，MIT）
- [Create Paper-World Videos](wiki/entries/create-paper-world-videos.md) — 真人实拍质感与复古欧洲剪纸互动短片：多轮打磨剧本和分镜后再交给视频模型（29★；README 拟采用 MIT，尚未加 LICENSE 文件）
- [Nyxera Anatomy](wiki/entries/nyxera-anatomy.md) — 把一个动作做成从画面里测量的解剖影片和可互动页面（3★，MIT；与讲技术概念的 Anatomy 不是同一条）
- [motlab](wiki/entries/motlab.md) — 镜头写成 Canvas 代码，审片器里批注再导出，不走视频生成模型（527★，MIT OR Apache-2.0）
- [Moodreel](wiki/entries/moodreel.md) — 先测量参考片的节奏和镜头，再蒸馏成风格包并写成新片（128★，MIT；从观察名单升级）
- [Content Skills](wiki/entries/contentskills.md) — 脚本、竖屏成片、发布和私信跟进技能包（213★，AGPL-3.0；Blotato 开源包）
- [OpenGame](wiki/entries/opengame.md) — 从可玩 HTML5 模板改游戏、测试并打包，同组织 OpenMotion 的游戏向产品（2,659★，Apache-2.0）
- [Game-Anything（港大 HKUDS）](wiki/entries/game-anything.md) — 把想学的主题做成规则真实的浏览器游戏：35 个 harness 技能，学习闭环是选主题 → 做成游戏 → 玩 → 回顾 → 再改（HKUDS/Game-Anything，3,943★，MIT）
- [Experience Engine Skill](wiki/entries/experience-engine-skill.md) — 把《体验引擎 / Designing Games》整理成编码 agent 的游戏设计评审手册：10 份手册按问题路由，先做减法与权衡审计（Justin-sky/experience-engine-skill，187★，MIT；非官方授权版本）
- [Game Autoresearch](wiki/entries/game-autoresearch.md) — 把游戏做成可训练的研究环境：Rust 模拟器、可视化回放、按预算迭代（技能在 gameautoresearch.github.io；本窗介绍帖 80 赞 / 59 收藏）
- [Reference to Game](wiki/entries/reference-to-game.md) — 从参考图/视频保住风格与配色，再做成可玩的游戏（382★，MIT）
- [reel-animated-explainer](wiki/entries/reel-animated-explainer.md) — 口播视频做成带逐词字幕和讲解动画的 Reel，不走视频生成模型（5★，MIT）
- [AutoClip](wiki/entries/autoclip.md) — 本地优先把长视频/链接切成各平台成片、封面、文案和发布包（17,578★，MIT；技能 + CLI/MCP）
- [riffsheet](wiki/entries/riffsheet.md) — 本地逐镜拆解约一分钟短视频，工具测量剪切/字幕/响度，agent 写出可复刻的 riffsheet（7★，MIT；需 ffmpeg 7+）
- [Demo Studio](wiki/entries/demo-studio.md) — 先批准分镜，再用 Playwright 录真实产品、剪辑并加旁白（2★，MIT；与 repo-cinema 的代码渲片不是同一条流水线）
- [Claude Shorts Skills](wiki/entries/claude-shorts-skills.md) — 家用电脑用 three.js + Remotion 做竖屏动画短片和 Minecraft 故事，不走 AI 视频生成器（408★，MIT；Linux 未测试）
- [Seedance 2.0 Prompt Skill](wiki/entries/seedance2-skill.md) — 即梦 Seedance 2.0 提示词：输入上限、@ 引用与 12 类场景（4,584★，MIT；仓最近推送停在 2026-09-19）
- [video-jumpcut-polish](wiki/entries/video-jumpcut-polish.md) — macOS 14+ 把口播/开箱毛片自动精剪并出五平台文案（本窗新发布，0★，MIT；需 ffmpeg，推荐 Apple Silicon）
- [HyperFrames（HeyGen 官方）](wiki/entries/hyperframes.md) — HTML 渲染成 MP4，官方技能包（89,560★，Apache-2.0；许多视频条目的上游）
- [gbro-collage-broll](wiki/entries/gbro-collage-broll.md) — 5 秒口播做成半调纸拼贴 B-roll，强制三闸门再调 Gemini Omni Flash（2,091★，MIT；仓最近推送停在 2026-07-15）
- [SeeCut](wiki/entries/seecut.md) — 口播精剪成网感短视频，渲染后用 Antigravity 看自己的成片再迭代（541★，PolyForm Noncommercial；商用需授权）
- [claude-code-video-toolkit](wiki/entries/claude-code-video-toolkit.md) — brief → 轮询任务 → 质检 MP4，偏开源模型自托管（2,751★，MIT）
- [Video Podcast Maker](wiki/entries/video-podcast-maker.md) — 主题 → 旁白解说/知识视频，Remotion 4K 渲染（1,733★，MIT）
- [YouTube Skills（ZeroPointRepo）](wiki/entries/youtube-skills.md) — 转写 / 搜索 / 频道 / 播放列表（1,230★，MIT；依赖 TranscriptAPI，与频道运营包 youtube-agent-skill 不同）
- [boring-video-studio](wiki/entries/boring-video-studio.md) — 先批准选题/文稿/分镜再交给制作；本窗更新了本地口播录音 skill（195★，MIT）
- [bilibili-douyin-notes](wiki/entries/bilibili-douyin-notes.md) — 把 B站/抖音/YouTube/小红书视频整理成 Markdown 课堂笔记（200★，MIT，本地字幕/识别）
- [scenario-selfie-hologram](wiki/entries/scenario-selfie-hologram.md) — 自拍登记成会说话的 3D 全息影像（依赖 Scenario MCP 与约 1.6 GB 本地安装）
- [subtitle-skills](wiki/entries/subtitle-skills.md) — 本地 SRT ↔ VTT 转换、检查、平移、合并与拆分（标准库，MIT）
- [split-for-x](wiki/entries/split-for-x.md) — 把一张图切成 X / Instagram 能对缝的多图，发布前出预览
- [OpenMotion](wiki/entries/openmotion.md) — 参考片 + 品牌套件重做成可编辑动效（11,251★，Apache-2.0；与 OpenMontage 不是同一项目）
- [huashu-motion](wiki/entries/huashu-motion.md) — 可指着画面局部改的产品发布片（本机作曲）
- [character-voice-lock](wiki/entries/character-voice-lock.md) — Seedance / Dreamina 角色声线锁定：先测文本，再用人声或「配音供体」固定参考
- [long-poster-making-video](wiki/entries/long-poster-making-video.md) — 1:4 四页长海报 + 42 光标线框成片制作过程
- [GIF 工厂（gif-factory）](wiki/entries/gif-factory.md) — 像素/插画/真人表情包与动态海报技能
- [video-use（browser-use）](wiki/entries/video-use.md) — 对话式剪辑口播/教程毛片
- [rea-video](wiki/entries/rea-video.md) — 任意视频逐镜逆向拆解
- [rea-games](wiki/entries/rea-games.md) — 记录游戏行为、写成 GAME.md、在另一引擎重建并逐帧验证（349★，MIT）
- [家族迁徙故事（family-migration-story）](wiki/entries/family-migration-story.md) — 族谱做成带出处的调研报告和土耳其语旁白地图视频（95★，MIT）
- [Perler-Bead MV Skill](wiki/entries/perler-bead-mv-skill.md) — 交互式像素拼豆风 1080p 动画 MV（3★，MIT；本窗介绍帖 46 赞）
- [Scenario Labs Skills](wiki/entries/scenario-labs-skills.md) — 图片/视频/音频/3D + 本机 DCC 技能包
- [gpx-3d-video](wiki/entries/gpx-3d-video.md) — GPX 轨迹同步 3D 路线叠加
- [Claude Animated Shorts](wiki/entries/claude-animated-shorts.md) — three.js + Remotion 本地渲染竖屏动画故事短片
- [Remotion Agent Skills（官方）](wiki/entries/remotion-skills.md)
- [fframes](wiki/entries/fframes.md) — 用 Rust/SVG 写代码出视频，官方技能（4,859★，MIT）
- [Motion Design Skills（iart）](wiki/entries/motion-design-skills.md) — 动效原则 + AE / Remotion（296★，MIT；与 LottieFiles 官方原则包不是同一仓）
- [video-talkcraft（口播 Remotion）](wiki/entries/video-talkcraft.md)
- [Lemo-Opuscar](wiki/entries/lemo-opuscar.md) — 代码成片风格工具箱
- [lemo-animi](wiki/entries/lemo-animi.md) — 一句话做定格动画短片（黏土/纸艺等八种材质），生图+代码逐帧，不走视频模型（100★，CC BY-NC 4.0）
- [vvv](wiki/entries/vvv.md) — Remotion 视频模板工厂
- [product-launch-motion](wiki/entries/product-launch-motion.md) — URL → 发布片
- [onetake](wiki/entries/onetake.md) — 一镜到底发布片 / 功能演示，带连贯性评分（非商业许可）
- [Spotlight Film](wiki/entries/spotlight-film.md) — Apple 发布会风格产品片，代码逐帧渲染
- [Motion Prompt](wiki/entries/motion-prompt.md) — 216 个带动态样例的动效/镜头/UI 名词库，勾选后按规格复现
- [dream-loop](wiki/entries/dream-loop.md) — 先梦目标截图，再由 critic 对照实机画面迭代高保真 3D/游戏画面
- [Open 3D Skills](wiki/entries/open-3d-skills.md) — three.js 场景 / 滚动影片 / 爆炸图 / 60fps 录制 8 件套
- [Blender Agent Skills](wiki/entries/blender-skills.md) — 28 个 Blender 5.2+/5.3 全流程技能（建模到导出/质检，1,246★）
- [LangCore Live2D Studio](wiki/entries/langcore-live2d-studio.md) — 一张角色设定图用 Nano Banana 3 拆成 47 层，做成零 SDK 的网页 Live2D 虚拟形象，本地 ARKit 52 面捕，6 阶段技能（Misakago/langcore-live2d-studio，317★，MIT；2026-12-09 新发布）
- [Blender Procedural Animation Skill](wiki/entries/blender-procedural-animation-skill.md) — 全程 Python 后台驱动 Blender 的 3D 短片制作：主控 + 建模 / 绑定 / 表演 / 调度 / 灯光 / 审片 / 交付 10 个技能（remi-kailli/blender-procedural-animation-skill，141★，MIT）
- [design:os 3D Blender](wiki/entries/design-os-3d-blender.md) — 本机 Blender 5.2 出机械件并做 3D 打印质检，MCP + 技能（jangtrinh/design-os-3d-blender，126★，PolyForm Shield 1.0.0，含非竞争条款）
- [creator-generalist](wiki/entries/creator-generalist.md) — 2D/3D/小游戏社媒成片技能包：先提问和廉价预览再渲染（310★，MIT；与 Blender Agent Skills、Open 3D Skills 互补）
- [image-to-sculpt](wiki/entries/image-to-sculpt.md) — 一张图 → 可对图度量的 Blender 雕刻技能
- [story-to-handdrawn-video](wiki/entries/story-to-handdrawn-video.md) — 中文故事 → 3:4 手绘动画
- [Muse Video Skill](wiki/entries/muse-video-skill.md) — 虚拟剧组：创意 → 剧本/分镜/美术/模型指令（38 案例库，94★；上游仍标开发中）
- [Cinematic Skill](wiki/entries/cinematic-skill.md) — 纯代码（Python/Skia）旁白电影，镜头对准旁白（635★，MIT；同作者另有 Open 3D Skills）
- [Bang Motion](wiki/entries/bang-motion.md) — 浏览器动效成片（非 PPT）
- [match-cut](wiki/entries/match-cut.md) — 接力匹配剪辑宣传片
- [teardown](wiki/entries/teardown.md) — 任意机器 → 可拆解的离线 3D 模拟器 + 60fps 讲解片
- [Inkworks](wiki/entries/inkworks-skill.md) — 工程图纸风的可交互 3D 原理页（发动机/泵等，277★，MIT；Open 3D Skills 同一作者，本窗新发布）
- [simulator](wiki/entries/simulator.md) — 把机场/工厂等行业做成玩具比例、可点击的离线模拟器并录成 60fps 片（19★，MIT）
- [Reelsmith Media](wiki/entries/reelsmith-media.md) — 素材文件夹 → 本地字幕对齐的竖版 Reel
- [Stickman Video Director](wiki/entries/stickman-video-director.md) — 不露脸火柴人动画出片
- [Zazzy Skills（animate-my-work）](wiki/entries/zazzy-skills.md) — Figma 画板分镜后用 Remotion 成片并踩点混音（新建仓，2★，MIT；音效/配乐文件另行保留）
- [3dviz-pro-max](wiki/entries/3dviz-pro-max.md) — 一句话做成可逛的 Three.js / Blender 场景，带案例与验收（1,410★，MIT；仓最近推送停在 2026-09-11）
- [Three.js Awesome Graphics Agent Skills](wiki/entries/threejs-awesome-graphics-agent-skills.md) — 约 28 个高质量 Three.js 画面技能 + router + 示例库（1,033★；v0.14.0，MIT AND GPL-3.0-only）
- [img2threejs](wiki/entries/img2threejs.md) — 把参考图重建成纯代码、可过质量门的过程式 Three.js 模型（22,198★，Apache-2.0）
- [Godogen](wiki/entries/godogen.md) — 在 Godot / Bevy / Babylon / three.js / HTML 里选型，并按预算生成精灵、三维和音效（7,455★，MIT；付费 API 先问再调）
- [Three.js Game Skills](wiki/entries/threejs-game-skills.md) — 10 个技能做可玩的 Three.js 浏览器游戏：导演路由 + 玩法 / AAA 画面与特效 / UI / 资源 / 验收（2,913★，MIT；本窗作者第一方更新）
- [Three.js Skills（CloudAI-X）](wiki/entries/cloudai-threejs-skills.md) — 对准 three.js r186 / R3F 9.8 的分面知识技能（CloudAI-X/threejs-skills，4,721★，MIT；与 Awesome Graphics、Game Skills 不是同一仓）
- [r3f-skills](wiki/entries/r3f-skills.md) — 9 个 React Three Fiber 技能，带 references（EnzeD/r3f-skills，138★；根目录未见 LICENSE）
- [Forma → Sculta](wiki/entries/forma.md) — 给 agent 用的轻量无头 3D 建模引擎，根目录有 SKILL.md，另提供 MCP/CLI（原 wrong-nebula/forma 已改名 [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)，16,633★，许可改为 GPL-3.0）
- [Hullyeah](wiki/entries/hullyeah.md) — 无头网格整理 / LOD / 凸包，可与 Forma 互补（wrong-nebula/hullyeah，9★，MIT OR Apache-2.0）
- [Jolteon](wiki/entries/jolteon.md) — 同一作者的轻量无头 3D 渲染器，CLI + MCP + `SKILL.md`，GPL-3.0（wrong-nebula/jolteon，3★；本窗介绍帖 47 赞 / 31 收藏）
- [world-taste](wiki/entries/world-taste.md) — 给 three.js / R3F / WebGPU 世界加艺术方向、真实参考图和浏览器验收（StarKnightt/world-taste，204★，MIT）
- [Visualize](wiki/entries/visualize.md) — 一句话做成有模型、旁白和独立终审的互动讲解（Aaryan1524/Visualize，208★，MIT；需 Node 24+）
- [papercraft](wiki/entries/papercraft.md) — 弹出式剪纸风 Three.js 游戏/场景/短片，带结构类型和出片脚本（262★，MIT；本窗介绍帖 190 赞）
- [diorama](wiki/entries/diorama.md) — 可旋转 Three.js 立体模型盒，先选像素/卡通外观和模型来源（710★，MIT）
- [Blueprint](wiki/entries/blueprint.md) — 草图或平面图建成会在图纸上自行组装的 Blender 房子，再拍走进去的短片（171★，MIT；从观察名单升级）
- [drama-skills（ZenStory）](wiki/entries/drama-skills.md) — 短剧/漫剧十二技能：点子或原著 → 剧本/分镜/提示词/成片（4,782★，MIT）
- [Oh Story（ZenStory 网文）](wiki/entries/oh-story.md) — 14 个网文技能：扫榜、拆文、大纲细纲、连载、去 AI 味与封面（zenstory-ai/oh-story-claudecode，9,085★，MIT；与短剧包不是同一仓）
- [CodeFilm Studio](wiki/entries/codefilm-studio.md) — 纯代码 WebGL2 / Canvas 做 1080p60 商业宣传片，32 套风格，零 AI 视频额度（新仓 3★，Apache-2.0；同作者另有 gif-factory）
- [BB-Video](wiki/entries/bb-video.md) — 纯代码画出讲解片 / 产品宣传片，37 种风格，给 URL 就能做宣传片（207★，MIT）
- [wallstreet-explainer](wiki/entries/wallstreet-explainer.md) — 华尔街式财经/科技解说短片：真新闻作证据，深蓝底 + 金色大数字，横竖屏、有口播/无人出镜四种模式（1,017★，MIT）
- [formant-voice](wiki/entries/formant-voice.md) — 不用录音也不用 TTS 模型，用 Klatt 共振峰合成复古语音并出频谱视频（MIT zip，作者站点分发）
- [spritecast](wiki/entries/spritecast.md) — 按游戏镜头角度从立绘生成 8 向精灵图 / 像素表（288★，MIT；出图走付费 API）
- [sprite-gen](wiki/entries/sprite-gen.md) — 一张立绘生成游戏精灵表 / 透明循环动画（4,306★，Apache-2.0；本窗 v4.4.0）
- [Agent Sprite Forge](wiki/entries/agent-sprite-forge.md) — 核准一张原画后为每个动作做图生视频，再抠图、循环并导出（6,178★，MIT；与 sprite-gen / spritecast / sprite-stacking 互补，出图需自备密钥或已登录 CLI）
- [Blender Skills（arjun988，94 个 MCP 技能）](wiki/entries/blender-skills-arjun.md) — 与已收录的 EL4CTEO/blender-skills 不是同一仓库（5,049★，MIT）
- [sprite-stacking](wiki/entries/sprite-stacking.md) — 四视图像素画雕刻叠层，做成可旋转伪 3D 精灵（450★，MIT；与 spritecast 互补）
- [h3-fight](wiki/entries/h3-fight.md) — MiniMax H3 打戏/运动提示词库 + 提交前检查（133★；工具 MIT，提示词库 CC BY-NC 4.0）

### 知识库 / 科学 / 其他高信号
- [Supervisor-Skills](wiki/entries/supervisor-skills.md) — HKUSTDial 博导科研经验技能集：Idea 评估、Intro 起草、证据门控论文写作与润色（HKUSTDial/Supervisor-Skills）
- [Aero Agent Skills](wiki/entries/aero-agent-skills.md) — 航空航天工程知识层：3,200 个标准映射技能，覆盖 ECSS / DO-178C / NASA，支持 npx skills / MCP / JetBrains（ashfordeOU/aero-agent-skills，Apache-2.0）
- [Stock Analysis Skill](wiki/entries/stock-analysis-skill.md) — 个股投研五步逆向验证技能：财务排雷、市值倒推、反证清单与关键因子红黄绿灯跟踪（tigersking520/stock-analysis-skill）
- [WhatsApp Skill for Claude](wiki/entries/whatsapp-mac-skill.md) — 只读读取 Mac 本地 WhatsApp 会话数据的 Claude 技能，免扫码、免 API、单会话不落盘（kaitila/whatsapp-skill）
- [qgis-agent](wiki/entries/qgis-agent.md) — 用 PyQGIS 做 GIS 与遥感分析：先规划、用 QGIS 自带工具、逐项核对结果（50★，MIT）
- [kicad-pcb-workflow](wiki/entries/kicad-pcb-workflow.md) — 用 agent + KiCad MCP 从规格做到 Gerber 的 8 个 PCB 技能，含验证门与 72 个真实踩坑（hminhphi/kicad-pcb-workflow，47★，MIT）
- [神灯 · 东方心理学](wiki/entries/shendeng.md) — 结构化的东方心理学方法，用于情绪疏导、关系分析与用户 / 文案洞察（txga01Lwz/shendeng，221★，CC BY-NC 4.0）
- [Co-op Anything](wiki/entries/coop-anything.md) — 让编码 agent 给单机游戏加联机 / 分屏合作，附 MCP server 与 27 个技能（cranebeaker/coop-anything，2,332★，MIT）
- [Chubby Skills](wiki/entries/chubby-skills.md) — 14 个技能把抖音 / B站 / 小红书 / 公众号等内容采集进本地 Markdown 知识库，带来源可回查（chubbyguan/chubbyskills，1,385★，MIT）
- [SWAT+ Builder](wiki/entries/swatplus-builder.md) — 一个 USGS 测站 ID → 搭建、运行并率定 SWAT+ 水文模型，附可声明结论的机器可读记录（AI-Hydro/swatplus-builder，5★，MIT）
- [GeoAI Skills](wiki/entries/geoai-skills.md) — 18 个地理空间分析技能，规定前提、检查与证据，数据撑不起结论时会停下（muend/geoai-skills，72★，MIT）
- [P-Accept](wiki/entries/p-accept.md) — 论文草稿与目标会议上一年度约 10 篇已录用论文匿名混排，逐维度比较以估计录用位置（mikutyan4/P-Accept，995★，MIT）
- [Paper-replication](wiki/entries/paper-replication.md) — 让 Codex / Claude Code 按论文公式与方法重建计算实验，复现图表并保留可审查证据链（PredictiveScienceLab/paper-replication-paper，22★，Apache-2.0）
- [Unsplat](wiki/entries/unsplat.md) — 3DGS 扫描在 Blender 中逐物体重建，配碰撞体与可改物理材质，导出 USD 供 Isaac Sim（bhqanhuit/unsplat，29★，MIT）
- [Academic Writing Skills](wiki/entries/academic-writing-skills.md) — 证据锁定的学术写作与审稿，英 / 繁中 / 简中，.docx 保留修订痕迹（WenyuChiou/academic-writing-skills，666★，MIT）
- [Quant Trading Math](wiki/entries/quant-trading-math.md) — 量化交易数学 10 层级 / 50 公式，禁止心算，Agent Skill + MCP（51bodila/quant-trading-math，3,775★，MIT）
- [Mechanical Engineering Skills（CMU Barati Lab）](wiki/entries/mechanical-engineering-skills.md) — 33 个机械工程技能：文字 / 草图转 CAD、图纸与 GD&T 审查、CFD/FEA、晶格反求、3D 打印监控、零件选型；19 个来自实验室论文并附复现教程（BaratiLab/mechanical-engineering-skills，321★，MIT）
- [FEMis](wiki/entries/femis-skill.md) — 有限元 / CAE 结果可信度把关：DIAGNOSTIC / VERIFIED 两状态 + 5 条硬规则（单位密度、平衡收敛、奇异点、GCI、人工判断边界），不驱动求解器（test1card/femis-skill，14★，Apache-2.0；介绍帖 76 收藏）
- [Qiaomu 3D](wiki/entries/qiaomu-3d.md) — 一句话写成 Forma 参数化脚本，出水密模型、4 视图预览、STL / GLB / STEP 与可旋转 3D 网页，无需 Blender（joeseesun/qiaomu-3d，44★，GPL-3.0）
- [persona-loop](wiki/entries/persona-loop.md) — 用真实模型生成数百条回复 + 盲审 reviewer 循环调 AI 角色人设，附真人盲测与封存验收（Eas00000n/persona-loop，143★，MIT）
- [GEEMu](wiki/entries/geemu-skill.md) — Google Earth Engine / geemap 遥感工作流：先确认 Project ID 并验证环境，内置本地知识库（sadassimov/geemu-skill，63★，MIT）
- [SciVisAgentSkills](wiki/entries/scivis-agent-skills.md) — ParaView / napari / VMD / TTK 四个科学可视化技能，配套 SciVisAgentBench（KuangshiAi/SciVisAgentSkills，41★，MIT）
- [非暴力沟通 Skill](wiki/entries/ayi-nonviolent-communication.md) — 把《非暴力沟通》做成「观察—感受—需要—请求」四要素引擎，按意图路由到话术改写 / 倾听 / 调解（ayi-ai/ayi-nonviolent-communication，198★，MIT）
- [kicad-happy](wiki/entries/kicad-happy.md) — KiCad 原理图 / PCB 审查：电源树、EMC 预检、SPICE、选型与制板准备，11 个技能（aklofas/kicad-happy，1.9k★，MIT）
- [pyconformal Agent Skill](wiki/entries/pyconformal.md) — 共形预测方法路由：按数据形态和覆盖要求选方法，护栏防止校准泄漏等破坏保证的错误（valeman/pyconformal，43★，MIT）
- [easyeda-agent](wiki/entries/easyeda-agent.md) — 嘉立创 EDA 专业版的 AI 自动化：数据手册建库、原理图、PCB 布局布线、DRC 与制造导出，CLI / Agent Skill / stdio MCP（zhoushoujianwork/easyeda-agent，1,472★，MIT；密集板布线需外部 Freerouting）
- [meta-analysis-skill](wiki/entries/meta-analysis-skill.md) — 系统综述与 Meta 分析：统计由 R 算红灯，七道人工签字闸门真阻断（15★）
- [sci-writing-geors](wiki/entries/sci-writing-geors.md) — 地理 / 遥感 SCI 写作四件套：论文、综述 / Meta、审稿回复、个人风格档案（65★）
- [HiLCoder](wiki/entries/hilcoder.md) — 电力电子拓扑生成并验证 FPGA 实时 HiL 求解器，ECCE 2026 论文配套（14★，非商业）
- [Quantum Skills](wiki/entries/quantum-skills.md) — 量子算法与编程：SKILL.md 路由 52 个指南，默认 UnitaryLab，可切 Qiskit / PennyLane（unitarylab/quantum-skills，48★）
- [cos顶会skill](wiki/entries/cos-topconf-skill.md) — 把顶会/专业文献炼成带原文核查和洁净室验收的领域科研 Skill（55★，MIT；元技能，不是发论文按钮）
- [Asking the Right Questions Skill](wiki/entries/asking-right-questions-skill.md) — 把《学会提问》蒸馏成 12 项审查方法，默认先提问、不擅自改写（0★，MIT；方法蒸馏，不能替代原书）
- [Optics Agent Skills](wiki/entries/optics-agent-skills.md) — 用 Optiland / RayOptics 分析镜头处方并交叉验证（3★，MIT）
- [AI Zemax Optical Design](wiki/entries/ai-zemax-optical-design.md) — 经 ZOS-API 驱动本机 OpticStudio 做分阶段光学设计（Jerry-del975/ai-zemax-optical-design，102★，MIT；需 Windows 与商业许可证，与上一条开源分析路径互补）
- [Aspice](wiki/entries/aspice.md) — 华盛顿大学 EMiT Lab：晶体管级 CMOS 设计、SPICE/Cadence 仿真与签核技能（JonathanLiu1401/Aspice，24★，MIT）
- [CST Paper Simulation Skills](wiki/entries/cst-paper-sim-skills.md) — 10 个技能把电磁论文复现到 CST 2025 仿真，含实测坑清单（Neil2DP/cst-paper-sim-skills，16★，MIT）
- [COMSOL Skills](wiki/entries/comsol-skills.md) — 经 mphserver / Java API 驱动本机 COMSOL 建模与仿真（2p1c/comsol-skills，57★，MIT；需 6.2+ 与商业许可证）
- [LTspice Agent Skill](wiki/entries/ltspice-agent-skill.md) — 读写/构建 LTspice 原理图并解析波形，注意编码与单位后缀（muhammad345ishar/ltspice-agent-skill，2★，MIT）
- [orcad-mcp](wiki/entries/orcad-mcp.md) — 经官方 Tcl/COM 让 agent 操作 OrCAD Capture / PSpice，并附 orcad-automate 技能（wbz2006/orcad-mcp，6★，MIT）
- [DFT Skills](wiki/entries/dft-skills.md) — 文献锚定的 DFT / AIMD / MLIP 工作流编排（17★，MIT；VASP 等求解器需自备许可；仓最近推送停在 2026-08-16）
- [SPSS Academic Workflow](wiki/entries/spss-academic-workflow.md) — 本机 SPSS 做中文实证，并导出表格与 LaTeX/PDF（33★，MIT；需 Windows 与 SPSS 许可）
- [Auto-Empirical Research Skills](wiki/entries/auto-empirical-research-skills.md) — 社科实证研究技能库，README 检索页写 1,151 个技能；介绍帖的「20 分钟顶刊 / 两万三千技能」未核实（5,199★，CC BY-SA 4.0）
- [android2linux](wiki/entries/android2linux.md) — 按机型把安卓手机刷成 postmarketOS / Ubuntu Touch；⚠ 可能变砖（266★，MIT）
- [活人感写作（human-writing）](wiki/entries/human-writing.md) — 卡兹克单独开源的中文活人感写作 skill（4,805★，MIT）
- [人话解码器（dyz-plain-talk-decoder）](wiki/entries/dyz-plain-talk-decoder.md) — 把通稿/宣传/热搜讲成人话，标可信度但不做最终专业意见（180★，MIT；v0.1.0 中文文本主路径）
- [赛博小晚 3.0](wiki/entries/cyber-xiaowan.md) — 把需求澄清和判断做成可跨宿主加载的思考技能（391★）
- [OpenMAIC](wiki/entries/openmaic.md) — 清华多 Agent 互动课堂的安装 / 生成 / 二开技能（44,605★，MIT）
- [Visual Learning Skill](wiki/entries/visual-learning-skill.md) — 把有步骤或部件关系的知识点做成可交互讲解页（24★，MIT）
- [Bookify](wiki/entries/bookify.md) — 讲义/幻灯片做成带 18 项校验的排版级 PDF 书或练习本，离线 Typst 编译（2★，MIT）
- [「动」悉万物（z-dongxi）](wiki/entries/z-dongxi.md) — 把内容做成会动的解析图（35 图型 / 27 风格），位于 tjxj/z-skills 包（684★；根目录未见 LICENSE）
- [jevgrep](wiki/entries/jevgrep.md) — 用自然语言问仓库行为在哪，返回相关文件和原文摘录（3,271★，MIT）
- [wechat-selkies](wiki/entries/wechat-selkies.md) — Docker 网页版微信/QQ + 通过桌面 API 操作的技能（4,533★，MIT）
- [wx-cli](wiki/entries/wx-cli.md) — 在 Apple Silicon Mac 上只读本机微信数据库，CLI / REST / SSE + 可加载技能（pandorafuture/wx-cli，1,180★，MIT；首次提取密钥需关 SIP）
- [lean-work](wiki/entries/lean-work.md) — 少走步、少读上下文，守住「没验证不说做完」（0★，MIT；对照样本很小）
- [Fingerprint Leaderboard Skill](wiki/entries/fingerprint-leaderboard-skill.md) — 给 Sentient 指纹排行榜写提交并本地回放评测（0★，MIT）
- [notebooklm-py](wiki/entries/notebooklm-py.md) — 非官方 Gemini Notebook（原 NotebookLM）Python API / CLI / 可加载技能（20,364★，MIT；走未文档化接口，装前看风险说明）
- [muse-grok-x-search](wiki/entries/muse-grok-x-search.md) — 给 Muse 补上只读 X 搜索（经 Grok Build CLI，227★，MIT）
- [x-post-reader](wiki/entries/x-post-reader.md) — 经 FxEmbed 免登录、免 API key 读 X（技能 + MCP + CLI，86★，MIT；搜索不是完整索引，仓最近推送停在 2026-10-18）
- [research-sources（rsrc）](wiki/entries/research-sources.md) — 补上网页搜索看不到的 X / Reddit / HN / YouTube 等，只读 CLI + 技能（244★，MIT；部分源走非官方接口）
- [NVIDIA Auto Ontology](wiki/entries/nvidia-auto-ontology.md) — 从元数据建本体，经 MCP/CLI/技能做可验证问数（16,159★，Apache-2.0）
- [Science Skills（Google DeepMind）](wiki/entries/science-skills.md) — 文献与生物信息公共库 / AlphaGenome 等约 40 个科研技能（3,536★，Apache-2.0）
- [Research Agent Skills](wiki/entries/research-agent-skills.md) — 文献、实验设计、分析、写作到引用核验与审稿，280+ 技能（KalarisLabs/research-agent-skills，238★，README 标 MIT；与 scientific-agent-skills 不是同一仓）
- [Geoscience Skills](wiki/entries/geoscience-skills.md) — 48 个地球科学技能：地震、测井、三维建模、反演与地统计等（SteadfastAsArt/geoscience-skills，95★，MIT；仓最近推送停在 2026-11-02）
- [MS/MS Structure Elucidation Skills](wiki/entries/msms-structure-elucidation-skills.md) — MIT Coley 组把串联质谱解析做成 16 个技能（coleygroup/msms-structure-elucidation.skills，3★，MIT；需计算环境和模型文件，不是鉴定结论）
- [fundraising](wiki/entries/fundraising-skill.md) — 融资 / LP / M&A 操盘护栏
- [Seed Skill](wiki/entries/seed-skill.md) — 种子轮 11 件套（与 fundraising 不是同一包；261★，MIT）
- [last30days-cn](wiki/entries/last30days-skill-cn.md) — 中文平台近 30 天讨论调研，互补 last30days
- [BLA / Blind LLM Agents](wiki/entries/bla-blind-llm-agents.md) — Counter-REA 加固 skill + MCP/CLI（防御自有产物）
- [ghidra-rpc](wiki/entries/ghidra-rpc.md) — Cellebrite Labs 出品，agent 驱动 Ghidra 做二进制逆向
- [khazix-skills（数字生命卡兹克）](wiki/entries/khazix-skills.md) — leader 定目标 / neat-freak 收工对齐 / 横纵分析 / agent-cast 让本机其他 AI 助手互相派活与审改（~22k★）
- [ljg-skills（李继刚）](wiki/entries/ljg-skills.md) — 26 个原子思考/写作/铸卡技能（MIT，约 7719★）
- [书脉（weread-atlas）](wiki/entries/weread-atlas.md) — 微信读书划线 → Obsidian 主题卡片 + 知识环地图
- [WilmAI](wiki/entries/wilmai.md) — 芬兰学校系统 Wilma：MCP + CLI + 家校晨报 skill
- [Obsidian Skills（官方 obsidianmd）](wiki/entries/obsidian-skills.md)
- [secondbrain-skills](wiki/entries/secondbrain-skills.md) — Obsidian 第二大脑：收录原文、编译 wiki、带引用作答（早期社区包，0★，MIT）
- [md2html](wiki/entries/md2html.md) — AI 长文档 → 带目录和图表的单文件 HTML
- [NVIDIA BioNeMo Agent Toolkit](wiki/entries/bionemo-agent-toolkit.md)
- [Chaperone（RosettaCommons）](wiki/entries/chaperone.md) — 蛋白质设计
- [leanrea（轻装逆向）](wiki/entries/leanrea.md) · [BAMA](wiki/entries/bama.md) — Build Any Mac App
- [史鉴人生抉择](wiki/entries/shiji-tongjian-decisions.md) — 史记/通鉴核源决策
- [blattify](wiki/entries/blattify.md) — 把 claudeblattman.com 的工作法用到现有项目：评估后带练（父仓库 487★，MIT）
- [HowToLiveLonger](wiki/entries/howtolivelonger.md) — 循证延寿数据集 + skill：先查 evidence.json 再给建议（~36.1k★，Unlicense）
- [coolapk-skills](wiki/entries/coolapk-skills.md) — 酷安技术知识整理成 139 个技能，带证据边界（MIT，仓库仍很新）
- [figures4papers](wiki/entries/figures4papers.md) — 投稿级 Matplotlib 作图 skill，示范图来自 Nature/NeurIPS 等（~11.8k★，CC BY-NC 4.0，商用不可直接用）
- [SciPlot Figure Skill](wiki/entries/sciplot-figure-skill.md) — VisualSpec + 分档质检出 PNG/SVG/PDF，可做审计包（peterbruce716-art/sciplot-figure-skill，26★，MIT；需 Python 3.14，仓最近推送停在 2026-09-08）
- [prism-plot](wiki/entries/prism-plot.md) — 调用本机 GraphPad Prism 做统计和出版图，p 值由原生引擎计算（Achuan-2/prism-plot，16★；README 写 MIT，仅 Windows，需正版 Prism；介绍帖 198 赞 / 192 收藏）
- [OpenReadout](wiki/entries/openreadout.md) — 不装厂商软件读 120+ 种实验仪器文件，CLI / MCP + 官方技能（openreadout/openreadout，17★，MIT OR Apache-2.0）
- [SciWrite](wiki/entries/sciwrite.md) — 科学/工程文稿写作审校：六轮赘词/语态/结构/术语/数字检查，基于 Sainani 课程（890★，CC-BY-4.0，DOI）
- [Scholarly Agent Skills](wiki/entries/scholarly-agent-skills.md) — 24 个英/日技能：主张-证据门禁、引用审计与文献检索（hideshi/scholarly-agent-skills，8★，MIT；仓最近推送停在 2026-10-21，责任在作者）
- [best-paper-writing-skill](wiki/entries/best-paper-writing-skill.md) — 按 CVPR/ICCV/NeurIPS 获奖论文笔法写摘要/引言/方法并规划配图（424★，CC BY 4.0；与 SciWrite、figures4papers 互补）
- [Paper Deconstruction](wiki/entries/paper-deconstruction.md) — 按目标刊会范文做四层拆解并编译成写作 Skill，可只读本地 Zotero（31★，MIT）
- [Zotero MCP](wiki/entries/zotero-mcp.md) — 用 `zotero-cli` 技能检索/阅读/批注自己的 Zotero 文献库，也可走 MCP 或官方插件（54yyyu/zotero-mcp，6,209★，MIT）
- [Rebuttal-Skills](wiki/entries/rebuttal-skills.md) — 讨论期选补实验、写回复并和模拟审稿人彩排（79★，MIT；涨分记录为作者自述）
- [screenwriting-skills](wiki/entries/screenwriting-skills.md) — 编剧/剧集/戏剧 27 个技能，中文技能正文、按提问语言作答（2,213★，MIT）
- [OpenMapStack Skills](wiki/entries/openmapstack-skills.md) — 开放 GIS 栈上的可复现地理空间分析：project.yaml + pipeline.py + 交互地图（84★，MIT）

---

## What counts as a good skill / 什么叫「好 skill」

A skill here = a multi-step recipe an agent can load: clear *when to use*, concrete steps, ideally a shareable `SKILL.md` / repo. An entry usually meets at least two of:

1. **Concrete recipe** — steps / checklist / `SKILL.md`（具体配方）
2. **Clear use case**（清晰使用场景）
3. **Verifiable material** — repo, gist, long post（可验证材料）
4. **Community signal** — a bonus, never the only reason（社区信号，加分项）

Details: [wiki/Home.md](wiki/Home.md).

---

## ➕ Submit a skill / 推荐一个 skill

Found (or built) a great skill? **[Open a "Submit a skill" issue](https://github.com/hqzhon/agent-skills-wiki/issues/new?template=submit-skill.yml)** or send a PR — see [CONTRIBUTING.md](CONTRIBUTING.md). Corrections and better install notes are just as welcome.

发现或自己做了好 skill？欢迎 [提 Issue](https://github.com/hqzhon/agent-skills-wiki/issues/new?template=submit-skill.yml) 或 PR，纠错、补安装说明也欢迎。

---

## Repo layout / 仓库结构

```
wiki/
  Catalog.md    # full index, newest first ← start here
  entries/      # one page per skill
  digests/      # what each scan found
  Home.md       # inclusion criteria
meta/
  last-scan.json
```

## Star history

[![Star History Chart](https://api.star-history.com/svg?repos=hqzhon/agent-skills-wiki&type=Date)](https://star-history.com/#hqzhon/agent-skills-wiki&Date)

## Related / 相关

- [OPC Opportunity Wiki](https://github.com/hqzhon/opc-opportunity-wiki) — one-person-company opportunities（一人公司机会清单）

## License

Content is licensed under [CC BY 4.0](LICENSE) — credit "Agent Skills Wiki" with a link to this repo. Quoted posts and upstream repositories remain the property of their authors.
本仓库内容采用 CC BY 4.0；被引用的推文与上游仓库版权归原作者。
