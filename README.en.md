<!--
  Routine note: keep entry counts and Recently Added synced with README.md.
  Run: python3 scripts/build_site.py && python3 scripts/build_site.py --check
-->
<p align="center">
  <img src="assets/social-preview.png" alt="Agent Skills Wiki — 1,000+ hand-picked, installable agent skills mined from X" width="100%">
</p>

<h1 align="center">Agent Skills Wiki</h1>

<p align="center">
  <b>1,000+ hand-picked, installable agent skills (<code>SKILL.md</code>) for Claude Code, Codex, Cursor, Gemini CLI &amp; more —<br>
  mined from X 3× daily, each checked against its upstream GitHub repo, covering both English and Chinese creators.</b><br>
  <a href="README.md"><b>🇨🇳 阅读中文版 (README.md)</b></a>
</p>

<p align="center">
  <a href="wiki/Catalog.md"><img src="https://img.shields.io/badge/skills-1018-2ea44f?style=flat-square" alt="Skills count"></a>
  <a href="https://hqzhon.github.io/agent-skills-wiki/"><img src="https://img.shields.io/badge/directory-Live%20Search-0969da?style=flat-square" alt="Live Searchable Directory"></a>
  <img src="https://img.shields.io/github/last-commit/hqzhon/agent-skills-wiki?label=updated&style=flat-square" alt="Last update">
  <img src="https://img.shields.io/badge/scans-3×%20daily-blue?style=flat-square" alt="Scanned 3x daily">
  <a href="feed.xml"><img src="https://img.shields.io/badge/RSS-Atom%20Feed-orange?style=flat-square" alt="Atom Feed"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey?style=flat-square" alt="CC BY 4.0"></a>
  <a href="https://github.com/hqzhon/agent-skills-wiki/stargazers"><img src="https://img.shields.io/github/stars/hqzhon/agent-skills-wiki?style=flat-square" alt="Stars"></a>
</p>

<p align="center">
  <a href="https://hqzhon.github.io/agent-skills-wiki/"><b>🔍 Live Search Directory</b></a> ·
  <a href="#-browse-by-category"><b>🗂️ Categories</b></a> ·
  <a href="wiki/Catalog.md"><b>📚 Full Catalog (1018)</b></a> ·
  <a href="wiki/digests/"><b>🆕 Scan Digests</b></a> ·
  <a href="#-top-picks"><b>⭐ Top Picks</b></a> ·
  <a href="#-submit-a-skill"><b>➕ Submit a Skill</b></a>
</p>

> 🔍 **Start here:** Browse and instant-search all **1,018** skills in the **[Live Web Directory](https://hqzhon.github.io/agent-skills-wiki/)**, subscribe via **[Atom Feed](feed.xml)**, or consume the machine-readable **[`index.json`](index.json)**.  
> Updated 3× daily at 08:00 · 14:00 · 20:00 (Asia/Shanghai / UTC+8).

---

## Why this wiki

| | |
| --- | --- |
| 🕒 **Fresh** | Scanned from X three times a day. New skills land here hours after their authors post them — not weeks later. |
| 🛡️ **Upstream-checked** | Every entry is checked against its upstream GitHub repository and original source post. No blind leaderboard scraping, no hype-only dumps. |
| 🗂️ **Built for 1,000+ skills** | Organized into 11 normalized category pages, full `Catalog.md`, `index.json`, Atom feed, and a zero-dependency searchable web UI. |
| 🌏 **EN + Chinese builder scene** | Tracks both global English releases and standout Chinese-ecosystem skills (design, video, Xiaohongshu/WeChat, A-share finance) that English lists miss. |

If this saves you time, a ⭐ **Star** helps others discover it.

---

## 🚀 Quick Start

1. Find a skill in the **[Live Directory](https://hqzhon.github.io/agent-skills-wiki/)** or **[Categories](#-browse-by-category)**. Each entry page documents *When to use · What it does · Install · Why it made the cut*.
2. Install via the open [`skills` CLI](https://github.com/vercel-labs/skills):
   ```bash
   npx skills add <owner>/<repo>          # e.g. npx skills add blader/humanizer
   ```
   Or copy the skill directory (containing `SKILL.md`) into your coding agent's skills path:
   - **Claude Code:** `~/.claude/skills/` (or `.claude/skills/`; plugin repos also support `/plugin marketplace add <owner>/<repo>`)
   - **Codex:** `~/.agents/skills/` or `~/.codex/skills/`
   - **Cursor:** `.cursor/skills/`
   - **Gemini CLI:** `~/.gemini/skills/`
3. Ask your agent to do the task — it loads the skill automatically when the description matches.

---

## 🗂️ Browse by Category

All **1,018** skills mapped into **11** normalized categories (full index: [`wiki/categories/README.md`](wiki/categories/README.md)):

| Category | Skills | Focus |
| --- | ---: | --- |
| [🛡️ Security & Skill Vetting](wiki/categories/security-and-vetting.md) | 101 | Supply-chain scanners, pre-install vetting, guardrails, static audits |
| [🏢 Official & Vendor Packs](wiki/categories/official-and-vendor.md) | 168 | First-party skills from Anthropic, Google, NVIDIA, AWS, Vercel, Microsoft, etc. |
| [⚙️ Engineering, Coding & DevOps](wiki/categories/engineering-and-coding.md) | 325 | Code review, TDD, refactoring, formal verification, DBs & toolchains |
| [🎬 Video, 3D & Creative Media](wiki/categories/video-and-media.md) | 327 | Remotion, Blender, 3D/CAD, animation, game art, audio & short-form video |
| [🎨 Design, UI & Visual Craft](wiki/categories/design-and-ui.md) | 200 | Frontend taste, anti-slop UI review, accessibility, SVG diagrams & decks |
| [🔬 Research, Academic & Science](wiki/categories/research-and-science.md) | 160 | Literature search, citations, LaTeX, bioinformatics, medical imaging & GIS |
| [🧠 Agent Meta & Workflows](wiki/categories/agent-meta-and-workflows.md) | 144 | Skill authoring/evals, context diet, long-term memory & multi-agent flows |
| [📣 Marketing, SEO & Growth](wiki/categories/marketing-and-growth.md) | 99 | SEO/GEO, copywriting, social media ops (X, YouTube, WeChat, XHS) & ads |
| [✍️ Writing & Productivity](wiki/categories/writing-and-productivity.md) | 90 | De-AI-ifying prose, Office-to-Markdown, language learning & utilities |
| [🤖 Browser & Device Automation](wiki/categories/browser-and-automation.md) | 83 | Headless browsers, computer use, mobile ADB, OS cleanup & messaging |
| [💹 Finance & Business](wiki/categories/finance-and-business.md) | 78 | Financial modeling, market data, quant forensics, pricing & career tools |

> Pre-1,000 curated topic archive (605+ picks): [`wiki/picks/featured-archive.md`](wiki/picks/featured-archive.md).

---

## ⭐ Top Picks

Standout community and first-party skill packs (click upstream repos for live star counts):

| Skill | Upstream Repo | What it does |
| --- | --- | --- |
| [Matt Pocock Skills](wiki/entries/mattpocock-skills.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | Small, composable engineering skills |
| [Superpowers](wiki/entries/superpowers.md) | [obra/superpowers](https://github.com/obra/superpowers) | Brainstorm → plan → TDD delivery workflow |
| [ECC](wiki/entries/ecc.md) | [affaan-m/ECC](https://github.com/affaan-m/ECC) | Agent harness OS: skills, memory, hooks, review |
| [gstack](wiki/entries/gstack.md) | [garrytan/gstack](https://github.com/garrytan/gstack) | Code review, QA, destructive-command guard & evidence PRs |
| [UI UX Pro Max](wiki/entries/ui-ux-pro-max.md) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Design-system intelligence for frontend UI work |
| [Taste Skill](wiki/entries/taste-skill.md) | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Art direction and browser checks for non-generic UIs |
| [Impeccable](wiki/entries/impeccable.md) | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Frontend design vocabulary and anti-slop review |
| [Addy Osmani Agent Skills](wiki/entries/addyosmani-agent-skills.md) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Production engineering lifecycle skill pack |
| [Google Official Skills](wiki/entries/google-skills.md) | [google/skills](https://github.com/google/skills) | Google's official 244-skill monorepo |
| [AWS Labs AI-DLC](wiki/entries/aidlc-workflows.md) | [awslabs/aidlc-workflows](https://github.com/awslabs/aidlc-workflows) | Adaptive software delivery workflows across agent harnesses |
| [Knowledge Work Plugins](wiki/entries/knowledge-work-plugins.md) | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | Anthropic's official role-based skill plugins |
| [Vercel Agent Skills](wiki/entries/vercel-agent-skills.md) | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Official React / Next.js / Vercel optimization skills |
| [Chrome DevTools MCP](wiki/entries/chrome-devtools-mcp.md) | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Official live-Chrome debugging MCP + 8 agent skills |
| [HyperFrames](wiki/entries/hyperframes.md) | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HeyGen official HTML-to-video renderer + agent skills |
| [Humanizer](wiki/entries/humanizer.md) | [blader/humanizer](https://github.com/blader/humanizer) | Removes 26 patterns of AI-sounding prose |
| [last30days](wiki/entries/last30days-skill.md) | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Synthesizes last 30 days of Reddit / X / HN discussions |
| [Marketing Skills](wiki/entries/marketingskills.md) | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | CRO, copywriting, SEO & customer research |
| [Obsidian Skills](wiki/entries/obsidian-skills.md) | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | Official Obsidian vault skills (Markdown, Bases, Canvas) |
| [PPT Master](wiki/entries/ppt-master.md) | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | Topic / PDF / DOCX → native editable `.pptx` |
| [text-to-cad](wiki/entries/text-to-cad.md) | [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad) | Physical product design: CAD, engineering drawings, FEA, 3D printing & KiCad PCB |
| [ljg-skills](wiki/entries/ljg-skills.md) | [lijigang/ljg-skills](https://github.com/lijigang/ljg-skills) | 26 atomic thinking & writing skills (Chinese) |

---

## 🆕 Recently Added (Latest 15)

Full newest-first index of all 1,018 skills: **[`wiki/Catalog.md`](wiki/Catalog.md)** · Per-scan logs: **[`wiki/digests/`](wiki/digests/)**.

| Skill | Summary | Upstream Repo | Added |
| --- | --- | --- | --- |
| [Reverse API Engineer](wiki/entries/reverse-api-engineer.md) | Capture browser HAR traffic and reverse-engineer typed API clients in 10 languages | [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) | 2026-12-26 |
| [AI Engineering from Scratch](wiki/entries/ai-engineering-from-scratch.md) | 542-lesson build-from-scratch AI engineering curriculum with an interactive tutor skill | [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | 2026-12-26 |
| [TypeUI DESIGN.md Extractor](wiki/entries/design-md-chrome.md) | Chrome extension that extracts any site's styles into a DESIGN.md or SKILL.md blueprint | [bergside/design-md-chrome](https://github.com/bergside/design-md-chrome) | 2026-12-26 |
| [slide-maker](wiki/entries/slides-maker.md) | Turn papers, repos, or docs into editable native .pptx decks with 30 templates & 4-design preview | [addsumtech/slides_maker](https://github.com/addsumtech/slides_maker) | 2026-12-26 |
| [MCK PPT Design Skill](wiki/entries/mck-ppt-design-skill.md) | McKinsey-style consulting PPT design system skill with 70 layouts, code QA & CJK font support | [likaku/Mck-ppt-design-skill](https://github.com/likaku/Mck-ppt-design-skill) | 2026-12-26 |
| [film-sejarah](wiki/entries/film-sejarah.md) | End-to-end Agent Skill to direct 1–10 min cinematic historical short films from fact-check to -14 LUFS MP4 | [setyamickala/film-sejarah](https://github.com/setyamickala/film-sejarah) | 2026-12-26 |
| [Conceptual Smooth Rigging](wiki/entries/conceptual-smooth-rigging.md) | Blender character rigging, scene-contact constraints & multi-view deformation QA skill for AI agents | [gokayfem/conceptual-smooth-rigging](https://github.com/gokayfem/conceptual-smooth-rigging) | 2026-12-26 |
| [Video Editing as Coding](wiki/entries/video-editing-as-coding.md) | Lift video into an executable Blender 3D scene program for coding agents to edit camera/physics before rendering | [nagara214/video-editing-as-coding](https://github.com/nagara214/video-editing-as-coding) | 2026-12-26 |
| [lowpoly-world-blender](wiki/entries/lowpoly-world-blender.md) | Standalone Blender (bpy) & glTF 2.0 (.glb) low-poly 3D asset Build-Review-Audit-Package Agent Skill | [daftAI2026/lowpoly-world-blender](https://github.com/daftAI2026/lowpoly-world-blender) | 2026-12-26 |
| [teach-me-everything](wiki/entries/teach-me-everything.md) | Turn any topic or notes into an offline interactive HTML textbook | [atharva557/teach-me-everything](https://github.com/atharva557/teach-me-everything) | 2026-12-25 |
| [video-prompting-skill](wiki/entries/video-prompting-skill.md) | Model-specific prompting & character consistency sheets for video AI | [Square-Zero-Labs/video-prompting-skill](https://github.com/Square-Zero-Labs/video-prompting-skill) | 2026-12-25 |
| [svgdiagram](wiki/entries/svgdiagram.md) | 1,073 publication-grade SVG diagram templates with local deterministic layout | [tonyzedginidze/svgdiagram](https://github.com/tonyzedginidze/svgdiagram) | 2026-12-25 |
| [Code2Image Master](wiki/entries/code2image-master.md) | Code-driven artwork skill across 101 styles × 61 techniques | [Correr-Zhou/code2image-master](https://github.com/Correr-Zhou/code2image-master) | 2026-12-25 |
| [Claude Code & Cursor Guardrails](wiki/entries/claude-code-guardrails-kit.md) | Permission matrix, branch-aware PreToolUse safety hooks & PR review skill | [wei1212wei/claude-code-guardrails-kit](https://github.com/wei1212wei/claude-code-guardrails-kit) | 2026-12-25 |
| [Blocky Animation Skill](wiki/entries/blocky-animation-skill.md) | Menu-driven 30s vertical 3D blocky video generator in pure code | [wtfdivyanshh/blocky-animation-skill](https://github.com/wtfdivyanshh/blocky-animation-skill) | 2026-12-25 |

---

## 🛡️ Skill Security & Verification

Following high-profile supply-chain poisoning campaigns against public skill leaderboards (such as JFrog's Dec 2026 `LeaderboardCoup` disclosure on `skills.sh`), every entry added here is **checked directly against its upstream GitHub repository, license, and original post** rather than scraped from install-count leaderboards.

> **Important boundary:** This directory is **human-curated and upstream-checked, not security-audited**. Upstream maintainers can change code at any time. Always inspect `SKILL.md` and bundled scripts before installing, and isolate untrusted skills in a sandbox.

Recommended vetting tools already cataloged here (all 101 in [🛡️ Security & Skill Vetting](wiki/categories/security-and-vetting.md)):
- [skillvet](wiki/entries/skillvet.md) — zero-dependency supply-chain firewall, forensics & `PreToolUse` gate
- [skill-guardian](wiki/entries/skill-guardian.md) — pre-install static safety check & local compromise scanner
- [hunt-compromised-skills](wiki/entries/hunt-compromised-skills.md) — read-only local audit recipe for poisoned skills
- [agentaudit](wiki/entries/agentaudit.md) — static audit of auto-run tasks, hooks & MCP configs before opening untrusted repos
- [skill-vetting-kit](wiki/entries/skill-vetting-kit.md) — manual review checklist before installing third-party skills
- [mimi-king](wiki/entries/mimi-king.md) — offline AST supply-chain verifier · [skillblock](wiki/entries/skillblock.md) — catches hidden ads & affiliate hijacking

---

## What counts as a good skill

An entry typically meets at least two of (see [`wiki/Home.md`](wiki/Home.md)):
1. **Concrete recipe** — actionable steps, checklist, or `SKILL.md`
2. **Clear use case** — clear trigger and problem solved
3. **Verifiable material** — public GitHub repo, gist, or full recipe
4. **Community signal** — stars or real usage (bonus, never the sole reason)

Skipped: pure ads, hype without steps, credential-scraping / ToS-violating automation, offensive red-team arsenals, and watermark-stripping tools.

---

## ➕ Submit a skill

Found or built a great skill? **[Open a "Submit a skill" issue](https://github.com/hqzhon/agent-skills-wiki/issues/new?template=submit-skill.yml)** or send a PR — see [CONTRIBUTING.md](CONTRIBUTING.md).

## Repo layout

```
docs/               # GitHub Pages live directory (index.html, index.json, feed.xml)
index.json          # Machine-readable catalog of all 1,018 skills
feed.xml            # Atom feed of the latest 30 scan digests
scripts/
  build_site.py     # Builds index.json, categories, feed.xml, docs/ + --check guard
wiki/
  Catalog.md        # Full newest-first table
  categories/       # 11 normalized category pages
  entries/          # One page per skill (When to use / What it does / Install / Why)
  digests/          # Per-scan logs & ecosystem signals
  picks/            # Historical featured picks archive
```

## Star history

[![Star History Chart](https://api.star-history.com/svg?repos=hqzhon/agent-skills-wiki&type=Date)](https://star-history.com/#hqzhon/agent-skills-wiki&Date)

## Related

- [OPC Opportunity Wiki](https://github.com/hqzhon/opc-opportunity-wiki) — one-person-company opportunities

## License

Content is licensed under [CC BY 4.0](LICENSE) — credit "Agent Skills Wiki" with a link to this repo. Quoted posts and upstream repositories remain the property of their authors.
