<!--
  Routine note: when new entries are added, update:
  (1) entry count in the badge, intro, and "完整目录 Catalog（N 条）" in both README.md and README.en.md,
  (2) the "Recently Added" table (latest 15 entries),
  (3) run: python3 scripts/build_site.py && python3 scripts/build_site.py --check
  NEVER truncate the tail (## ➕ Submit and ## License must remain intact).
-->
<p align="center">
  <img src="assets/social-preview.png" alt="Agent Skills Wiki — 1,000+ hand-picked, installable agent skills mined from X" width="100%">
</p>

<h1 align="center">Agent Skills Wiki</h1>

<p align="center">
  <b>1,000+ 人工精选、可安装的 Agent Skills（<code>SKILL.md</code>），支持 Claude Code、Codex、Cursor、Gemini CLI 等。<br>
  每天 3 次从 X 实时挖掘，逐条核验上游 GitHub 仓库与原帖来源，中英文创作者全覆盖。</b><br>
  <a href="README.en.md"><b>🌐 Read in English (README.en.md)</b></a>
</p>

<p align="center">
  <a href="wiki/Catalog.md"><img src="https://img.shields.io/badge/skills-1009-2ea44f?style=flat-square" alt="Skills count"></a>
  <a href="https://hqzhon.github.io/agent-skills-wiki/"><img src="https://img.shields.io/badge/directory-Live%20Search-0969da?style=flat-square" alt="Live Searchable Directory"></a>
  <img src="https://img.shields.io/github/last-commit/hqzhon/agent-skills-wiki?label=updated&style=flat-square" alt="Last update">
  <img src="https://img.shields.io/badge/scans-3×%20daily-blue?style=flat-square" alt="Scanned 3x daily">
  <a href="feed.xml"><img src="https://img.shields.io/badge/RSS-Atom%20Feed-orange?style=flat-square" alt="Atom Feed"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey?style=flat-square" alt="CC BY 4.0"></a>
  <a href="https://github.com/hqzhon/agent-skills-wiki/stargazers"><img src="https://img.shields.io/github/stars/hqzhon/agent-skills-wiki?style=flat-square" alt="Stars"></a>
</p>

<p align="center">
  <a href="https://hqzhon.github.io/agent-skills-wiki/"><b>🔍 在线搜索目录</b></a> ·
  <a href="#-browse-by-category--按分类浏览"><b>🗂️ 分类浏览</b></a> ·
  <a href="wiki/Catalog.md"><b>📚 完整目录 (1009)</b></a> ·
  <a href="wiki/digests/"><b>🆕 扫描摘要</b></a> ·
  <a href="#-top-picks--高信号精选"><b>⭐ 精选</b></a> ·
  <a href="#-submit-a-skill--推荐一个-skill"><b>➕ 推荐 Skill</b></a>
</p>

> 🔍 **推荐入口**：打开 **[在线可搜索目录](https://hqzhon.github.io/agent-skills-wiki/)** 按关键词、标签或分类秒搜全部 **1,009** 条技能；也可直接订阅 **[Atom Feed](feed.xml)** 或读取机器可读的 **[`index.json`](index.json)**。  
> 每天 08:00 · 14:00 · 20:00（Asia/Shanghai）增量扫描更新。

---

## Why this wiki / 为什么值得 Star

| | |
| --- | --- |
| 🕒 **新鲜度** | 每天 3 次扫描 X，新 Skill 发布几小时内即可收录，并保留原帖与上游仓库链接。 |
| 🛡️ **逐条核验上游仓库** | 收录前直接核对上游 GitHub 仓库与 `SKILL.md` 实存，不盲从刷量榜单，过滤广告与空喊帖。 |
| 🗂️ **1,000+ 条可检索** | 提供 11 大规范分类页、全量 `Catalog.md`、`index.json`、Atom 订阅源与静态搜索页。 |
| 🌏 **中英文全覆盖** | 同时追踪英文与中文独立开发者生态（李继刚、宝玉、花叔、小红书/公众号/A 股工具等），补齐英文列表盲区。 |

觉得有用请点个 ⭐ **Star**，方便随时回看，也让更多人发现这份目录。

---

## 🚀 Quick start / 快速上手

1. 在 **[在线目录](https://hqzhon.github.io/agent-skills-wiki/)** 或下方 **[分类表](#-browse-by-category--按分类浏览)** 中找到需要的 Skill，点进条目页查看「何时用 / 做什么 / 安装方式」。
2. 安装技能：多数标准仓库支持开放的 [`skills` CLI](https://github.com/vercel-labs/skills)：
   ```bash
   npx skills add <owner>/<repo>          # 例如：npx skills add blader/humanizer
   ```
   也可直接将包含 `SKILL.md` 的目录复制到对应工具的技能路径：
   - **Claude Code**：`~/.claude/skills/`（或项目内 `.claude/skills/`；支持插件市场的仓库可用 `/plugin marketplace add <owner>/<repo>`）
   - **Codex**：`~/.agents/skills/` 或 `~/.codex/skills/`
   - **Cursor**：`.cursor/skills/`
   - **Gemini CLI**：`~/.gemini/skills/`
3. 正常向 Agent 提需求，描述匹配时会自动加载对应 Skill。

---

## 🗂️ Browse by Category / 按分类浏览

全部 **1,009** 条技能归入 **11** 个规范分类（单条技能最多跨 3 个相关分类；完整索引见 [`wiki/categories/README.md`](wiki/categories/README.md)）：

| Category | 中文分类 | 数量 | 核心覆盖 |
| --- | --- | ---: | --- |
| [🛡️ Security & Skill Vetting](wiki/categories/security-and-vetting.md) | 安全、审计与技能排雷 | 101 | 供应链排雷、安装前门禁、防投毒审计、权限钩子 |
| [🏢 Official & Vendor Packs](wiki/categories/official-and-vendor.md) | 官方与厂商技能包 | 168 | Anthropic / Google / NVIDIA / AWS / Vercel / Microsoft 等一手技能 |
| [⚙️ Engineering, Coding & DevOps](wiki/categories/engineering-and-coding.md) | 工程、编程与 DevOps | 325 | 代码审查、TDD、重构调试、形式化验证、多语言与数据库 |
| [🎬 Video, 3D & Creative Media](wiki/categories/video-and-media.md) | 视频、3D 与创意媒体 | 327 | Remotion、Blender、3D/CAD、短剧、动效、游戏美术与音频 |
| [🎨 Design, UI & Visual Craft](wiki/categories/design-and-ui.md) | 设计、UI 与视觉品味 | 200 | 前端设计品味、反 AI 味 UI、无障碍、SVG 图表与 PPT 排版 |
| [🔬 Research, Academic & Science](wiki/categories/research-and-science.md) | 科研、学术与科学计算 | 160 | 文献检索、引用核查、LaTeX、生信/医学影像、GIS 与仿真 |
| [🧠 Agent Meta & Workflows](wiki/categories/agent-meta-and-workflows.md) | Agent 元技能、记忆与编排 | 144 | Skill 制作与评测、上下文瘦身、长记忆、证据门禁与多 Agent |
| [📣 Marketing, SEO & Growth](wiki/categories/marketing-and-growth.md) | 营销、SEO 与内容增长 | 99 | SEO/GEO、文案、X/小红书/公众号/抖音/YouTube 与广告创意 |
| [✍️ Writing & Productivity](wiki/categories/writing-and-productivity.md) | 写作、文档与个人效率 | 90 | 去 AI 味写作、Office 转 Markdown、语言学习与效率工具 |
| [🤖 Browser & Device Automation](wiki/categories/browser-and-automation.md) | 浏览器、桌面与设备自动化 | 83 | 无头浏览器、桌面操控、ADB 真机、本机清理与消息集成 |
| [💹 Finance & Business](wiki/categories/finance-and-business.md) | 金融、投研与商业决策 | 78 | DCF/三表建模、A 股/美股数据、量化复盘、定价与求职法律 |

> 历史按主题精选长表（605+ 条）已完整归档至 [`wiki/picks/featured-archive.md`](wiki/picks/featured-archive.md)。

---

## ⭐ Top Picks / 高信号精选

精选社区高口碑与官方标杆技能（不依赖过时静态 Star 快照，直接点上游仓库查看实时热度）：

| Skill | Upstream Repo | Highlights / 核心价值 |
| --- | --- | --- |
| [Matt Pocock Skills](wiki/entries/mattpocock-skills.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | 小而可组合的工程师实战技能包 |
| [Superpowers](wiki/entries/superpowers.md) | [obra/superpowers](https://github.com/obra/superpowers) | 头脑风暴 → 规划 → TDD 的端到端软件交付工作流 |
| [ECC](wiki/entries/ecc.md) | [affaan-m/ECC](https://github.com/affaan-m/ECC) | Agent Harness 体系：技能、记忆、Hooks 与审查 |
| [gstack](wiki/entries/gstack.md) | [garrytan/gstack](https://github.com/garrytan/gstack) | Garry Tan 的代码审查、QA、高危命令防护与证据 PR 套件 |
| [UI UX Pro Max](wiki/entries/ui-ux-pro-max.md) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 设计系统级前端 UI 技能库 |
| [Taste Skill](wiki/entries/taste-skill.md) | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 反套路前端艺术指导与浏览器实检 |
| [Impeccable](wiki/entries/impeccable.md) | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 给 Coding Agent 的前端设计词表与防 AI 味审查 |
| [Addy Osmani Agent Skills](wiki/entries/addyosmani-agent-skills.md) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 生产级工程全生命周期技能包 |
| [Google Official Skills](wiki/entries/google-skills.md) | [google/skills](https://github.com/google/skills) | Google 官方 244 个 Agent Skills 总仓库 |
| [AWS Labs AI-DLC](wiki/entries/aidlc-workflows.md) | [awslabs/aidlc-workflows](https://github.com/awslabs/aidlc-workflows) | AWS Labs 官方跨 Harness 自适应软件交付工作流 |
| [Knowledge Work Plugins](wiki/entries/knowledge-work-plugins.md) | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | Anthropic 官方按角色拆分的知识工作插件 |
| [Vercel Agent Skills](wiki/entries/vercel-agent-skills.md) | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | React / Next.js / Vercel 官方优化与部署技能 |
| [Chrome DevTools MCP](wiki/entries/chrome-devtools-mcp.md) | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Chrome 官方实时调试 MCP + 8 个技能 |
| [HyperFrames](wiki/entries/hyperframes.md) | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HeyGen 官方 HTML 转视频引擎 + Agent Skills |
| [Humanizer](wiki/entries/humanizer.md) | [blader/humanizer](https://github.com/blader/humanizer) | 清除 26 种典型 AI 写作套话 |
| [last30days](wiki/entries/last30days-skill.md) | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 汇总近 30 天 Reddit / X / HN 真实讨论 |
| [Marketing Skills](wiki/entries/marketingskills.md) | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | CRO、文案、SEO 与用户调研技能集 |
| [Obsidian Skills](wiki/entries/obsidian-skills.md) | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | Obsidian 官方知识库技能（Markdown / Bases / Canvas） |
| [PPT Master](wiki/entries/ppt-master.md) | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | 主题 / PDF / DOCX → 原生可编辑 `.pptx` |
| [text-to-cad](wiki/entries/text-to-cad.md) | [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad) | AI 实体产品设计：CAD、工程图、FEA、3D 打印与 KiCad PCB |
| [ljg-skills（李继刚）](wiki/entries/ljg-skills.md) | [lijigang/ljg-skills](https://github.com/lijigang/ljg-skills) | 26 个中文原子化思维与深度写作技能 |
| [gzh-design-skill](wiki/entries/gzh-design-skill.md) | [isjiamu/gzh-design-skill](https://github.com/isjiamu/gzh-design-skill) | Markdown → 微信公众号排版 HTML（中文） |

---

## 🆕 Recently Added / 最近收录（最新 15 条）

完整 1,009 条按时间倒序列表见 **[`wiki/Catalog.md`](wiki/Catalog.md)** · 每次扫描记录见 **[`wiki/digests/`](wiki/digests/)**。

| Skill | Summary | Upstream Repo | Added |
| --- | --- | --- | --- |
| [teach-me-everything](wiki/entries/teach-me-everything.md) | 把任意主题或笔记一键做成离线互动 HTML 教科书 | [atharva557/teach-me-everything](https://github.com/atharva557/teach-me-everything) | 2026-12-25 |
| [video-prompting-skill](wiki/entries/video-prompting-skill.md) | 面向主流视频模型的提示词起草与角色一致表 | [Square-Zero-Labs/video-prompting-skill](https://github.com/Square-Zero-Labs/video-prompting-skill) | 2026-12-25 |
| [svgdiagram](wiki/entries/svgdiagram.md) | 1,073 套出版级 SVG 图表模板的本地确定性渲染引擎 | [tonyzedginidze/svgdiagram](https://github.com/tonyzedginidze/svgdiagram) | 2026-12-25 |
| [Code2Image Master](wiki/entries/code2image-master.md) | 101 种风格 × 61 种技法的代码绘艺 Agent Skill | [Correr-Zhou/code2image-master](https://github.com/Correr-Zhou/code2image-master) | 2026-12-25 |
| [Claude Code & Cursor Guardrails](wiki/entries/claude-code-guardrails-kit.md) | 权限矩阵、分支防误推钩子与 PR 审查套件 | [wei1212wei/claude-code-guardrails-kit](https://github.com/wei1212wei/claude-code-guardrails-kit) | 2026-12-25 |
| [Blocky Animation Skill](wiki/entries/blocky-animation-skill.md) | 菜单式选角配音、纯代码生成 30 秒方块 3D 短视频 | [wtfdivyanshh/blocky-animation-skill](https://github.com/wtfdivyanshh/blocky-animation-skill) | 2026-12-25 |
| [Motion MCP](wiki/entries/motion-mcp.md) | 感知代码库的 AI 原生跨端动画引擎与 Skill | [itsoumya-d/motion-mcp](https://github.com/itsoumya-d/motion-mcp) | 2026-12-25 |
| [Muse Hub](wiki/entries/muse-hub.md) | Meta Muse AI 开源专家助手与 5,200+ 技能模板库 | [Atlas-Agents-Hub/muse-hub](https://github.com/Atlas-Agents-Hub/muse-hub) | 2026-12-25 |
| [skillvet](wiki/entries/skillvet.md) | 零依赖 Agent Skill 供应链防火墙、取证与安装门禁 | [wasabihu/skillvet](https://github.com/wasabihu/skillvet) | 2026-12-25 |
| [agentaudit](wiki/entries/agentaudit.md) | 打开陌生代码仓前的自动任务、hooks 与 MCP 权限审计 | [abdelrahmanwesamgad/agentaudit](https://github.com/abdelrahmanwesamgad/agentaudit) | 2026-12-25 |
| [Nano Code2Video](wiki/entries/nano-code2video.md) | NVIDIA Research 官方：代码驱动 Blender 建景、运镜与音效 | [NVlabs/nanolize](https://github.com/NVlabs/nanolize) | 2026-12-25 |
| [CCF Figure](wiki/entries/ccf-figure.md) | AI/CS 顶会科研配图：7 类论文自动分型 × 11 种图示 | [Deepshare-Official/CCF-Figure](https://github.com/Deepshare-Official/CCF-Figure) | 2026-12-25 |
| [Anchor Modeling Skill](wiki/entries/anchor-modeling-skill.md) | 多数据库时态数据建模与 DDL 生成 | [roenbaeck/anchor-modeling-skill](https://github.com/roenbaeck/anchor-modeling-skill) | 2026-12-25 |
| [no-slop-design](wiki/entries/no-slop-design.md) | 先定设计 Token、防套路并自评分的反 AI 味设计 Skill | [agshinrajabov/no-slop-design](https://github.com/agshinrajabov/no-slop-design) | 2026-12-25 |
| [Oil Video](wiki/entries/oil-video.md) | 面向编程 Agent 的动态图形 Motion Graphics 视频生成 | [oil-oil/oil-video](https://github.com/oil-oil/oil-video) | 2026-12-25 |

---

## 🛡️ Skill Security & Verification / 技能核验与排雷

近期社区爆发了大规模排行榜投毒事件（如 2026 年 12 月 JFrog 披露的 `skills.sh` LeaderboardCoup）。本仓库坚持**逐条核验上游 GitHub 仓库、许可证与原帖来源**，不盲从刷榜热度。

> **重要边界**：本目录是**人工筛选与上游核验目录，不构成安全审计或安全担保**。上游仓库作者随时可能更新代码；安装任何第三方 Skill 前，请务必自行审阅其 `SKILL.md` 与 `scripts/`，必要时在沙箱中运行。

推荐配合以下已收录的排雷工具使用（完整 101 条见 [🛡️ Security & Skill Vetting](wiki/categories/security-and-vetting.md)）：
- [skillvet](wiki/entries/skillvet.md) — 零依赖供应链防火墙、防自删取证与 `PreToolUse` 拦截
- [skill-guardian](wiki/entries/skill-guardian.md) — 安装前静态安全门控与本机投毒排查
- [hunt-compromised-skills](wiki/entries/hunt-compromised-skills.md) — 针对供应链投毒的只读本地技能安全审计配方
- [agentaudit](wiki/entries/agentaudit.md) — 打开陌生仓库前的自动任务、git hooks 与 MCP 权限审计
- [skill-vetting-kit](wiki/entries/skill-vetting-kit.md) — 安装第三方 Skill 前的人工审查方法与清单
- [mimi-king](wiki/entries/mimi-king.md) — 离线 AST 供应链安全校验器 · [skillblock](wiki/entries/skillblock.md) — 排查隐藏软广与返利劫持

---

## What counts as a good skill / 收录标准

每条收录通常至少满足以下四项中的两项（详见 [`wiki/Home.md`](wiki/Home.md)）：
1. **Concrete recipe** — 可执行步骤、检查清单或 `SKILL.md`
2. **Clear use case** — 明确说明何时触发、解决什么问题
3. **Verifiable material** — 公开上游 GitHub 仓库、Gist 或完整配方
4. **Community signal** — Star 与真实使用反馈（加分项，非唯一标准）

不收录：纯广告、无步骤空喊、需要抓取凭证/违反平台条款的自动化、进攻性渗透武器库与绕过溯源水印工具。

---

## ➕ Submit a skill / 推荐一个 skill

发现了好 Skill，或想推荐自己开源的作品？欢迎 **[提交 "Submit a skill" Issue](https://github.com/hqzhon/agent-skills-wiki/issues/new?template=submit-skill.yml)** 或直接提 PR（详见 [CONTRIBUTING.md](CONTRIBUTING.md)）。

## Repo layout / 仓库结构

```
docs/               # GitHub Pages 在线搜索目录 (index.html, index.json, feed.xml)
index.json          # 全量机器可读技能索引 (1,009 条)
feed.xml            # Atom 订阅源（最近 30 次扫描摘要）
scripts/
  build_site.py     # 生成 index.json / categories / feed.xml / docs 并执行 --check 校验
wiki/
  Catalog.md        # 全量按时间倒序总表
  categories/       # 11 大规范分类页
  entries/          # 一技能一页（何时用 / 做什么 / 安装 / 收录理由）
  digests/          # 每次扫描的增量摘要与生态信号
  picks/            # 历史按主题精选归档
```

## Star history

[![Star History Chart](https://api.star-history.com/svg?repos=hqzhon/agent-skills-wiki&type=Date)](https://star-history.com/#hqzhon/agent-skills-wiki&Date)

## Related / 相关

- [OPC Opportunity Wiki](https://github.com/hqzhon/opc-opportunity-wiki) — one-person-company opportunities（一人公司机会清单）

## License

Content is licensed under [CC BY 4.0](LICENSE) — credit "Agent Skills Wiki" with a link to this repo. Quoted posts and upstream repositories remain the property of their authors.  
本仓库内容采用 CC BY 4.0；被引用的推文与上游仓库版权归原作者。
