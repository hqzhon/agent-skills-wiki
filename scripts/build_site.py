#!/usr/bin/env python3
"""
Build structured outputs for Agent Skills Wiki:
  - index.json & docs/index.json
  - wiki/categories/*.md & wiki/categories/README.md
  - feed.xml & docs/feed.xml (Atom 1.0 from latest 30 digests)
  - docs/index.html & docs/.nojekyll (searchable static directory)

Usage:
  python3 scripts/build_site.py          # generate all artifacts
  python3 scripts/build_site.py --check  # validate README, Catalog, and generated outputs
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
from typing import Any

REPO_OWNER = "hqzhon"
REPO_NAME = "agent-skills-wiki"
REPO_URL = f"https://github.com/{REPO_OWNER}/{REPO_NAME}"
PAGES_URL = f"https://{REPO_OWNER}.github.io/{REPO_NAME}/"

ROOT = Path(__file__).resolve().parent.parent
WIKI_DIR = ROOT / "wiki"
ENTRIES_DIR = WIKI_DIR / "entries"
DIGESTS_DIR = WIKI_DIR / "digests"
CATEGORIES_DIR = WIKI_DIR / "categories"
CATALOG_PATH = WIKI_DIR / "Catalog.md"
DOCS_DIR = ROOT / "docs"

# Ordered normalized categories: (slug, en_name, zh_name, icon, description_en, description_zh, keywords)
CATEGORIES = [
    (
        "security-and-vetting",
        "Security & Skill Vetting",
        "安全、审计与技能排雷",
        "🛡️",
        "Supply-chain scanners, skill vetting checklists, guardrails, static audits, and security reviews.",
        "供应链扫描、第三方技能安装前排雷、安全钩子、权限审计与防投毒工具。",
        {
            "security", "audit", "supply-chain", "skill-vetting", "malware", "firewall",
            "forensics", "pretooluse", "skill-audit", "guardrails", "pentest", "vuln",
            "vulnerability", "cve", "crypto", "pqc", "post-quantum", "compliance",
            "privacy", "sandbox", "trust-gate", "anti-ad", "repo-scan", "secrets",
            "secret-scanning", "sbom", "siem", "wazuh", "xdr", "bug-bounty", "appsec",
            "zero-trust", "auth", "oauth", "xss", "owasp", "install-hygiene",
            "skill-verifier", "skills-sh",
        },
    ),
    (
        "official-and-vendor",
        "Official & Vendor Packs",
        "官方与厂商技能包",
        "🏢",
        "First-party skills published by major tech companies, labs, and open-source maintainers.",
        "由头部科技公司、实验室与开源框架官方发布和维护的一手技能包。",
        {
            "official", "anthropic", "google", "microsoft", "aws", "nvidia", "vercel",
            "cloudflare", "android", "apple", "openai", "huggingface", "neo4j",
            "sanity", "mathworks", "autodesk", "ansys", "tencent", "alibaba", "feishu", "lark",
        },
    ),
    (
        "video-and-media",
        "Video, 3D & Creative Media",
        "视频、3D 与创意媒体",
        "🎬",
        "Programmatic video, Remotion, Blender, 3D modeling, animation, audio, music, and game art.",
        "代码出视频、Remotion、Blender、3D 建模、动效、音频配乐、游戏美术与短剧工作流。",
        {
            "video", "3d", "animation", "blender", "remotion", "motion", "ffmpeg",
            "audio", "music", "midi", "sound", "sfx", "live2d", "vrm", "cad",
            "threejs", "three-js", "webgl", "webgpu", "shader", "shaders", "gamedev",
            "game-dev", "godot", "unity", "unreal", "ue5", "pixel-art", "sprite",
            "sprites", "isometric", "vfx", "cinematic", "short-form", "shorts",
            "reels", "seedance", "veo", "kling", "minimax", "subtitle", "editing",
            "previs", "camera", "vtuber", "avatar", "tts", "voice", "podcast",
            "image", "image-gen", "parallax", "claymation", "manga", "anime",
            "comic", "storyboard", "film", "media", "photography",
        },
    ),
    (
        "design-and-ui",
        "Design, UI & Visual Craft",
        "设计、UI 与视觉品味",
        "🎨",
        "Frontend taste, design systems, anti-slop UI review, accessibility, SVG diagrams, and slides.",
        "前端设计品味、设计系统、去 AI 味 UI 审查、无障碍、SVG 图表与演示文稿排版。",
        {
            "design", "ui", "ux", "frontend", "css", "tailwind", "svg", "diagram",
            "diagrams", "flowchart", "infographic", "slides", "pptx", "presentation",
            "deck", "typography", "icon", "icons", "accessibility", "a11y", "wcag",
            "anti-slop", "taste", "hig", "design-system", "wireframe", "prototype",
            "mockup", "figma", "canvas", "cover", "poster", "card", "carousel",
            "branding", "visual", "layout", "chart", "charts", "dataviz", "data-viz",
            "visualization", "html-slides", "drawio", "mermaid", "architecture-diagram",
        },
    ),
    (
        "research-and-science",
        "Research, Academic & Science",
        "科研、学术与科学计算",
        "🔬",
        "Literature search, citation verification, LaTeX papers, bioinformatics, GIS, medical imaging, and engineering simulation.",
        "文献检索、引用核查、LaTeX 论文写作、生物信息、医学影像、GIS 遥感与工程仿真。",
        {
            "research", "academic", "science", "scientific", "paper", "papers",
            "latex", "citation", "citations", "zotero", "pubmed", "arxiv",
            "bioinformatics", "biology", "medical", "clinical", "pathology",
            "genomics", "drug-discovery", "chemistry", "physics", "hydrology",
            "gis", "geospatial", "remote-sensing", "qgis", "fea", "fem", "cfd",
            "simulink", "matlab", "originpro", "jupyter", "notebook", "statistics",
            "data-science", "education", "learning", "textbook", "flashcards",
            "math", "aerospace", "ifc", "bim", "fpga", "pcb", "kicad", "robotics",
        },
    ),
    (
        "finance-and-business",
        "Finance, Investing & Business",
        "金融、投研与商业决策",
        "💹",
        "Equity research, financial modeling, quant forensics, A-share/US market data, pricing, and career/legal workflows.",
        "财报与 DCF 建模、量化复盘、A 股/美股数据、SaaS 定价付费墙、法律与求职决策。",
        {
            "finance", "financial", "investing", "investment", "stock", "stocks",
            "a-share", "quant", "trading", "macro", "liquidity", "equity", "dcf",
            "valuation", "excel", "xlsx", "accounting", "market-data", "paywall",
            "pricing", "monetization", "saas", "startup", "business", "legal",
            "career", "resume", "interview", "recruiting", "hr", "pm", "product",
            "ecommerce", "e-commerce", "voc", "procurement", "negotiation", "web3",
            "crypto-data", "onchain", "maritime", "shipping",
        },
    ),
    (
        "marketing-and-growth",
        "Marketing, SEO & Content Growth",
        "营销、SEO 与内容增长",
        "📣",
        "SEO/GEO, copywriting, social media operations (X, Xiaohongshu, WeChat, Douyin, YouTube), and ad creative.",
        "SEO/GEO、爆款文案、X/小红书/公众号/抖音/YouTube 运营、广告创意与增长转化。",
        {
            "marketing", "seo", "geo", "growth", "copywriting", "social-media",
            "twitter", "x", "xiaohongshu", "xhs", "wechat", "gzh", "douyin",
            "youtube", "tiktok", "ads", "ad-creative", "cro", "conversion",
            "landing-page", "launch", "newsletter", "content", "creator",
            "branding-growth", "outreach", "sales", "gtm", "b2b", "lead-gen",
            "novel", "fanqie",
        },
    ),
    (
        "browser-and-automation",
        "Browser, Desktop & Device Automation",
        "浏览器、桌面与设备自动化",
        "🤖",
        "Headless browsers, computer use, mobile ADB/iOS control, local OS maintenance, and messaging integrations.",
        "浏览器自动化、桌面操控、Android/iOS 真机控制、本机运维清理与消息工具集成。",
        {
            "browser", "browser-automation", "playwright", "puppeteer", "chrome",
            "devtools", "computer-use", "desktop", "macos", "windows", "linux",
            "android", "ios", "adb", "mobile", "whatsapp", "telegram", "slack",
            "email", "gmail", "calendar", "vm", "docker", "ssh", "tailscale",
            "disk-cleanup", "storage", "scraping", "crawler", "firecrawl",
            "phone", "sms", "voice-call",
        },
    ),
    (
        "agent-meta-and-workflows",
        "Agent Meta, Memory & Skill Authoring",
        "Agent 元技能、记忆与多 Agent 编排",
        "🧠",
        "Creating/compiling/evaluating skills, context & token diet, long-term memory, and multi-agent orchestration.",
        "制作/编译/评测 Skill、上下文与 Token 瘦身、跨会话记忆、证据门禁与多 Agent 并行编排。",
        {
            "meta", "skill-authoring", "skill-creation", "skill-compiler", "memory",
            "context", "token-optimization", "multi-agent", "orchestration",
            "subagent", "workflow", "workflows", "planning", "verification",
            "evidence", "eval", "evals", "benchmark", "benchmarks", "harness",
            "prompting", "prompt-engineering", "plugin", "plugins", "marketplace",
            "obsidian", "wiki", "knowledge-base", "pkm", "rag", "ontology",
        },
    ),
    (
        "writing-and-productivity",
        "Writing, Docs & Personal Productivity",
        "写作、文档与个人效率",
        "✍️",
        "Humanizing AI prose, technical documentation, Markdown conversion, language learning, and personal utilities.",
        "去 AI 味写作、技术文档、Office 转 Markdown、语言学习、笔记整理与个人效率工具。",
        {
            "writing", "anti-ai-slop", "humanizer", "editing-prose", "docs",
            "documentation", "markdown", "markitdown", "pdf", "docx", "office",
            "language", "english", "translation", "learning-language", "notes",
            "productivity", "adhd", "thinking", "brainstorming", "creativity",
            "psychology", "health", "longevity", "fitness", "dating", "shopping",
            "price-compare", "travel",
        },
    ),
    (
        "engineering-and-coding",
        "Engineering, Coding & DevOps",
        "工程、编程与 DevOps",
        "⚙️",
        "Code review, TDD, refactoring, debugging, formal verification, databases, APIs, and language-specific toolchains.",
        "代码审查、测试驱动开发、重构调试、形式化验证、数据库、API 与多语言工程工具链。",
        {
            "engineering", "coding", "code-review", "testing", "tdd", "qa",
            "debugging", "refactoring", "architecture", "backend", "api", "openapi",
            "database", "sql", "postgres", "graph", "devops", "ci", "cd", "git",
            "github", "pr", "rust", "python", "typescript", "javascript", "go",
            "java", "kotlin", "swift", "csharp", "dotnet", "php", "symfony",
            "react", "nextjs", "vue", "flutter", "kmp", "compose", "cli", "mcp",
            "performance", "formal-verification", "tla", "llm-internals", "weights",
            "infrastructure", "cloud", "edge", "serverless", "wordpress",
        },
    ),
]


def parse_catalog() -> list[dict[str, Any]]:
    text = CATALOG_PATH.read_text(encoding="utf8")
    rows: list[dict[str, Any]] = []
    row_re = re.compile(
        r"^\|\s*\[([^\]]+)\]\((entries/([^)]+)\.md)\)\s*\|\s*([^|]*)\|\s*([^|]*)\|\s*(\d{4}-\d{2}-\d{2})\s*\|"
    )
    for line in text.splitlines():
        m = row_re.match(line.strip())
        if not m:
            continue
        display_name, rel_path, slug, tags_raw, source_raw, added_date = m.groups()
        tags = [t.strip().lower() for t in tags_raw.split(",") if t.strip()]
        src_url_m = re.search(r"\((https?://[^)]+)\)", source_raw)
        source_url = src_url_m.group(1) if src_url_m else ""
        src_handle_m = re.search(r"\[([^\]]+)\]", source_raw)
        source_handle = src_handle_m.group(1) if src_handle_m else source_raw.strip()
        rows.append(
            {
                "slug": slug,
                "display_name": display_name.strip(),
                "tags": tags,
                "source_url": source_url,
                "source_handle": source_handle,
                "added_date": added_date.strip(),
                "entry_path": f"wiki/{rel_path}",
            }
        )
    return rows


def extract_section(text: str, heading: str) -> str:
    m = re.search(
        rf"^##\s+{re.escape(heading)}\s*\n(.*?)(?=^##\s+|\Z)",
        text,
        flags=re.MULTILINE | re.DOTALL | re.IGNORECASE,
    )
    if not m:
        return ""
    body = m.group(1).strip()
    lines = [re.sub(r"^[-*]\s+", "", l.strip()) for l in body.splitlines() if l.strip()]
    joined = " ".join(lines)
    joined = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", joined)
    joined = re.sub(r"\x60([^\x60]+)\x60", r"\1", joined)
    joined = re.sub(r"\*\*([^*]+)\*\*", r"\1", joined)
    joined = re.sub(r"\s+", " ", joined).strip()
    return joined


def parse_entry(slug: str) -> dict[str, Any]:
    path = ENTRIES_DIR / f"{slug}.md"
    if not path.exists():
        return {"title": slug, "summary": "", "upstream_repo": "", "upstream_url": "", "extra_tags": []}
    text = path.read_text(encoding="utf8")
    title_m = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
    title = title_m.group(1).strip() if title_m else slug

    tags_m = re.search(r"^\*\*Tags:\*\*\s*(.+)$", text, flags=re.MULTILINE)
    extra_tags = [t.strip().lower() for t in tags_m.group(1).split(",") if t.strip()] if tags_m else []

    when_to_use = extract_section(text, "When to use")
    what_it_does = extract_section(text, "What it does")
    summary = when_to_use or what_it_does
    if len(summary) > 180:
        summary = summary[:177].rstrip(" ,.;，。；") + "…"

    upstream_repo = ""
    upstream_url = ""
    for m in re.finditer(r"https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)", text):
        owner, repo = m.group(1), m.group(2).rstrip(".,;)").removesuffix(".git")
        if owner.lower() == REPO_OWNER.lower() and repo.lower() == REPO_NAME.lower():
            continue
        if owner.lower() in {"topics", "search", "settings", "issues", "pulls", "marketplace", "explore"}:
            continue
        upstream_repo = f"{owner}/{repo}"
        upstream_url = f"https://github.com/{upstream_repo}"
        break

    return {
        "title": title,
        "summary": summary,
        "upstream_repo": upstream_repo,
        "upstream_url": upstream_url,
        "extra_tags": extra_tags,
    }


def split_name_and_paren(display_name: str) -> tuple[str, str]:
    m = re.match(r"^([^（(]+?)[（(]([^）)]+)[）)]$", display_name.strip())
    if m and len(m.group(2)) >= 6:
        return m.group(1).strip(), m.group(2).strip()
    return display_name.strip(), ""


def classify_skill(tags: list[str], slug: str, name: str, summary: str) -> tuple[str, list[str]]:
    tag_set = set(tags)
    haystack = f"{slug} {name} {summary}".lower()
    scores: dict[str, int] = {}

    for cat_slug, _en, _zh, _icon, _den, _dzh, kws in CATEGORIES:
        score = 0
        for kw in kws:
            if kw in tag_set:
                score += 4
            elif len(kw) >= 4 and re.search(rf"\b{re.escape(kw)}\b", haystack):
                score += 1
        if cat_slug == "security-and-vetting" and any(
            k in slug for k in ("vet", "guard", "audit", "security", "compromis", "mimi-king", "skillblock", "vuln", "pqc")
        ):
            score += 6
        if cat_slug == "official-and-vendor" and ("official" in tag_set or "官方" in name):
            score += 5
        if score > 0:
            scores[cat_slug] = score

    if not scores:
        if any(w in haystack for w in ("视频", "短剧", "动画", "剪辑", "分镜", "3d", "漫剧", "口播", "配音")):
            scores["video-and-media"] = 2
        elif any(w in haystack for w in ("设计", "封面", "排版", "图表", "ppt", "幻灯片", "界面", "海报")):
            scores["design-and-ui"] = 2
        elif any(w in haystack for w in ("论文", "科研", "学术", "文献", "医学", "生物", "病理", "期刊")):
            scores["research-and-science"] = 2
        elif any(w in haystack for w in ("金融", "股", "基金", "投研", "财报", "量化", "定价", "简历", "招聘")):
            scores["finance-and-business"] = 2
        elif any(w in haystack for w in ("小红书", "公众号", "抖音", "文案", "营销", "seo", "广告", "流量")):
            scores["marketing-and-growth"] = 2
        elif any(w in haystack for w in ("安全", "审计", "投毒", "漏洞", "木马", "排雷")):
            scores["security-and-vetting"] = 2
        elif any(w in haystack for w in ("写作", "去 ai 味", "降重", "笔记", "翻译", "英语", "学习")):
            scores["writing-and-productivity"] = 2
        else:
            scores["engineering-and-coding"] = 1

    cat_order = [c[0] for c in CATEGORIES]
    ranked = sorted(scores.items(), key=lambda kv: (-kv[1], cat_order.index(kv[0])))
    primary = ranked[0][0]
    matched = [k for k, v in ranked if v >= 4][:3]
    if primary not in matched:
        matched.insert(0, primary)
    return primary, matched


def build_records() -> list[dict[str, Any]]:
    rows = parse_catalog()
    records: list[dict[str, Any]] = []
    for row in rows:
        entry = parse_entry(row["slug"])
        merged_tags = list(dict.fromkeys(row["tags"] + entry["extra_tags"]))
        short_name, paren_desc = split_name_and_paren(row["display_name"])
        summary = paren_desc or entry["summary"] or short_name
        primary_cat, all_cats = classify_skill(
            merged_tags, row["slug"], row["display_name"], f"{summary} {entry['summary']}"
        )
        records.append(
            {
                "slug": row["slug"],
                "name": short_name,
                "display_name": row["display_name"],
                "summary": summary,
                "category": primary_cat,
                "categories": all_cats,
                "tags": merged_tags[:12],
                "upstream_repo": entry["upstream_repo"],
                "source_url": row["source_url"],
                "source_handle": row["source_handle"],
                "added_date": row["added_date"],
                "entry_path": row["entry_path"],
                "github_url": f"{REPO_URL}/blob/main/{row['entry_path']}",
            }
        )
    return records


def write_index_json(records: list[dict[str, Any]]) -> None:
    payload = [
        {
            "slug": r["slug"],
            "name": r["name"],
            "summary": r["summary"],
            "category": r["category"],
            "categories": r["categories"],
            "tags": r["tags"],
            "upstream_repo": r["upstream_repo"],
            "source_url": r["source_url"],
            "added_date": r["added_date"],
            "entry_path": r["entry_path"],
            "github_url": r["github_url"],
        }
        for r in records
    ]
    serialized = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    (ROOT / "index.json").write_text(serialized, encoding="utf8")
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "index.json").write_text(serialized, encoding="utf8")


def write_categories(records: list[dict[str, Any]]) -> dict[str, int]:
    CATEGORIES_DIR.mkdir(parents=True, exist_ok=True)
    valid_files = {f"{c[0]}.md" for c in CATEGORIES} | {"README.md"}
    for f in CATEGORIES_DIR.glob("*.md"):
        if f.name not in valid_files:
            f.unlink()

    buckets: dict[str, list[dict[str, Any]]] = {c[0]: [] for c in CATEGORIES}
    for r in records:
        for c in r["categories"]:
            if c in buckets:
                buckets[c].append(r)

    for cat_slug, en_name, zh_name, icon, den, dzh, _kws in CATEGORIES:
        items = buckets[cat_slug]
        lines = [
            f"# {icon} {en_name} · {zh_name}",
            "",
            f"> {den}  ",
            f"> {dzh}",
            "",
            f"**{len(items)} skills** in this category · [← All Categories](README.md) · [Full Catalog](../Catalog.md) · [Searchable Web Directory]({PAGES_URL})",
            "",
            "| Skill | Summary | Upstream Repo | Added |",
            "| --- | --- | --- | --- |",
        ]
        for it in items:
            name_esc = it["name"].replace("|", "\\|")
            sum_esc = it["summary"].replace("|", "\\|")
            repo_col = (
                f"[{it['upstream_repo']}](https://github.com/{it['upstream_repo']})"
                if it["upstream_repo"]
                else (f"[{it['source_handle']}]({it['source_url']})" if it["source_url"] else "—")
            )
            lines.append(
                f"| [{name_esc}](../entries/{it['slug']}.md) | {sum_esc} | {repo_col} | {it['added_date']} |"
            )
        lines.append("")
        (CATEGORIES_DIR / f"{cat_slug}.md").write_text("\n".join(lines), encoding="utf8")

    idx_lines = [
        "# Browse Skills by Category / 按分类浏览",
        "",
        f"All **{len(records)}** skills in [Agent Skills Wiki](../../README.md) grouped into **{len(CATEGORIES)}** normalized categories (a skill may appear in up to 3 relevant categories).",
        "",
        f"👉 Prefer instant search & filtering? Open the **[Live Searchable Directory]({PAGES_URL})**.",
        "",
        "| Category | 中文分类 | Skills | Description |",
        "| --- | --- | ---: | --- |",
    ]
    for cat_slug, en_name, zh_name, icon, den, _dzh, _kws in CATEGORIES:
        cnt = len(buckets[cat_slug])
        idx_lines.append(f"| [{icon} {en_name}]({cat_slug}.md) | {zh_name} | {cnt} | {den} |")
    idx_lines.append("")
    (CATEGORIES_DIR / "README.md").write_text("\n".join(idx_lines), encoding="utf8")
    return {c[0]: len(buckets[c[0]]) for c in CATEGORIES}


def parse_digest_timestamp(filename: str) -> str:
    m = re.match(r"^(\d{4}-\d{2}-\d{2})-(\d{2})(\d{2})\.md$", filename)
    if m:
        date_part, hh, mm = m.groups()
        return f"{date_part}T{hh}:{mm}:00+08:00"
    m2 = re.match(r"^(\d{4}-\d{2}-\d{2})\.md$", filename)
    if m2:
        return f"{m2.group(1)}T12:00:00+08:00"
    return datetime.now().strftime("%Y-%m-%dT%H:%M:%S+08:00")


def write_feed_xml(records: list[dict[str, Any]]) -> None:
    digests = sorted(DIGESTS_DIR.glob("*.md"), key=lambda p: p.name, reverse=True)[:30]
    updated_ts = parse_digest_timestamp(digests[0].name) if digests else "2026-12-25T20:00:00+08:00"

    entries_xml: list[str] = []
    for dp in digests:
        text = dp.read_text(encoding="utf8")
        title_m = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
        title = title_m.group(1).strip() if title_m else f"Scan Digest — {dp.stem}"
        ts = parse_digest_timestamp(dp.name)
        link = f"{REPO_URL}/blob/main/wiki/digests/{dp.name}"

        bullets = [
            re.sub(r"\s+", " ", l.strip())
            for l in text.splitlines()
            if re.match(r"^(\d+\.\s+\*\*|-\s+\[)", l.strip())
        ][:15]
        summary_text = "\n".join(bullets) if bullets else text[:600].strip()

        entries_xml.append(
            "  <entry>\n"
            f"    <id>{html.escape(link)}</id>\n"
            f"    <title>{html.escape(title)}</title>\n"
            f'    <link href="{html.escape(link)}" rel="alternate" type="text/html"/>\n'
            f"    <updated>{ts}</updated>\n"
            f'    <summary type="text">{html.escape(summary_text)}</summary>\n'
            "  </entry>"
        )

    feed_xml = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<feed xmlns="http://www.w3.org/2005/Atom">\n'
        f"  <id>{REPO_URL}/</id>\n"
        "  <title>Agent Skills Wiki — Daily Scan Digests</title>\n"
        f"  <subtitle>{len(records)}+ hand-picked agent skills (SKILL.md) mined from X 3x daily, each checked against its upstream GitHub repo.</subtitle>\n"
        f'  <link href="{PAGES_URL}feed.xml" rel="self" type="application/atom+xml"/>\n'
        f'  <link href="{PAGES_URL}" rel="alternate" type="text/html"/>\n'
        f'  <link href="{REPO_URL}" rel="related" type="text/html"/>\n'
        f"  <updated>{updated_ts}</updated>\n"
        "  <author>\n"
        "    <name>Jackie Zhong (@hqzhon)</name>\n"
        f"    <uri>https://github.com/{REPO_OWNER}</uri>\n"
        "  </author>\n"
        + "\n".join(entries_xml)
        + "\n</feed>\n"
    )
    (ROOT / "feed.xml").write_text(feed_xml, encoding="utf8")
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "feed.xml").write_text(feed_xml, encoding="utf8")


def write_docs_site(records: list[dict[str, Any]]) -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf8")

    last_date = max((r["added_date"] for r in records), default="2026-12-25")
    cat_meta = [{"slug": c[0], "en": c[1], "zh": c[2], "icon": c[3]} for c in CATEGORIES]
    cat_meta_json = json.dumps(cat_meta, ensure_ascii=False)

    html_doc = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Agent Skills Wiki — __TOTAL__+ Hand-Picked AI Agent Skills</title>
  <meta name="description" content="__TOTAL__+ hand-picked, installable agent skills (SKILL.md) for Claude Code, Codex, Cursor &amp; Gemini CLI — each checked against its upstream GitHub repo.">
  <link rel="alternate" type="application/atom+xml" title="Agent Skills Wiki Digests" href="./feed.xml">
  <style>
    :root {
      --bg: #ffffff;
      --surface: #f6f8fa;
      --card: #ffffff;
      --border: #d8dee4;
      --text: #1f2328;
      --muted: #59636e;
      --accent: #0969da;
      --accent-soft: #ddf4ff;
      --sec-bg: #fff8c5;
      --sec-border: #d4a72c;
      --sec-text: #7d4e00;
      --pill-bg: #eff2f5;
      --pill-active: #1f2328;
      --pill-active-text: #ffffff;
      --shadow: 0 1px 2px rgba(31, 35, 40, 0.05);
    }
    [data-theme="dark"] {
      --bg: #0d1117;
      --surface: #161b22;
      --card: #161b22;
      --border: #30363d;
      --text: #e6edf3;
      --muted: #8b949e;
      --accent: #58a6ff;
      --accent-soft: #1f334d;
      --sec-bg: #2b2111;
      --sec-border: #9e6a03;
      --sec-text: #f2cc60;
      --pill-bg: #21262d;
      --pill-active: #e6edf3;
      --pill-active-text: #0d1117;
      --shadow: 0 1px 3px rgba(0, 0, 0, 0.35);
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Noto Sans SC", Helvetica, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
    }
    a { color: var(--accent); text-decoration: none; }
    a:hover { text-decoration: underline; }
    .wrap { max-width: 1120px; margin: 0 auto; padding: 0 18px; }
    header {
      border-bottom: 1px solid var(--border);
      background: var(--surface);
      padding: 20px 0 18px;
    }
    .topbar {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 10px;
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 1.35rem;
      font-weight: 700;
      letter-spacing: -0.02em;
    }
    .badge {
      font-size: 0.78rem;
      font-weight: 600;
      padding: 2px 8px;
      border-radius: 999px;
      background: var(--accent-soft);
      color: var(--accent);
    }
    .actions { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
    .btn {
      border: 1px solid var(--border);
      background: var(--card);
      color: var(--text);
      border-radius: 8px;
      padding: 6px 11px;
      font-size: 0.85rem;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }
    .btn:hover { border-color: var(--accent); text-decoration: none; }
    .subtitle {
      margin: 0 0 10px;
      color: var(--muted);
      font-size: 0.96rem;
      max-width: 820px;
    }
    .trust-note {
      display: inline-flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
      font-size: 0.84rem;
      padding: 6px 11px;
      border-radius: 8px;
      background: var(--sec-bg);
      border: 1px solid var(--sec-border);
      color: var(--sec-text);
    }
    .controls {
      position: sticky;
      top: 0;
      z-index: 20;
      background: var(--bg);
      border-bottom: 1px solid var(--border);
      padding: 14px 0 12px;
    }
    .search-row {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 10px;
    }
    .search-input {
      flex: 1 1 280px;
      padding: 10px 14px;
      font-size: 0.96rem;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: var(--card);
      color: var(--text);
      outline: none;
    }
    .search-input:focus { border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }
    select.sort-select {
      padding: 10px 12px;
      font-size: 0.9rem;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: var(--card);
      color: var(--text);
      cursor: pointer;
    }
    .pills {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }
    .pill {
      border: 1px solid transparent;
      background: var(--pill-bg);
      color: var(--text);
      border-radius: 999px;
      padding: 5px 11px;
      font-size: 0.82rem;
      cursor: pointer;
      white-space: nowrap;
    }
    .pill:hover { border-color: var(--accent); }
    .pill.active {
      background: var(--pill-active);
      color: var(--pill-active-text);
      font-weight: 600;
    }
    .pill.sec-highlight {
      border-color: var(--sec-border);
      background: var(--sec-bg);
      color: var(--sec-text);
    }
    .pill.sec-highlight.active {
      background: var(--sec-border);
      color: #ffffff;
    }
    .meta-bar {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      padding: 14px 0 8px;
      font-size: 0.86rem;
      color: var(--muted);
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
      gap: 14px;
      padding-bottom: 24px;
    }
    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px 16px;
      box-shadow: var(--shadow);
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .card-head {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 8px;
    }
    .card-title {
      font-size: 1rem;
      font-weight: 650;
      color: var(--text);
      word-break: break-word;
    }
    .card-date {
      font-size: 0.76rem;
      color: var(--muted);
      white-space: nowrap;
      padding-top: 2px;
    }
    .card-summary {
      margin: 0;
      font-size: 0.88rem;
      color: var(--muted);
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }
    .card-tags {
      display: flex;
      flex-wrap: wrap;
      gap: 5px;
    }
    .tag {
      font-size: 0.74rem;
      padding: 1px 7px;
      border-radius: 6px;
      background: var(--pill-bg);
      color: var(--muted);
    }
    .card-links {
      margin-top: auto;
      padding-top: 6px;
      border-top: 1px solid var(--border);
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      font-size: 0.82rem;
    }
    .load-more-wrap {
      text-align: center;
      padding: 8px 0 36px;
    }
    .load-more {
      padding: 10px 22px;
      font-size: 0.92rem;
      font-weight: 600;
      border-radius: 10px;
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--text);
      cursor: pointer;
    }
    .load-more:hover { border-color: var(--accent); }
    footer {
      border-top: 1px solid var(--border);
      padding: 20px 0 32px;
      font-size: 0.84rem;
      color: var(--muted);
      text-align: center;
    }
    @media (max-width: 600px) {
      .grid { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <header>
    <div class="wrap">
      <div class="topbar">
        <div class="brand">
          <span>Agent Skills Wiki</span>
          <span class="badge" id="totalBadge">__TOTAL__ skills</span>
        </div>
        <div class="actions">
          <a class="btn" href="__REPO_URL__" target="_blank" rel="noopener">⭐ GitHub</a>
          <a class="btn" href="./feed.xml" target="_blank" rel="noopener">📡 Atom Feed</a>
          <a class="btn" href="./index.json" target="_blank" rel="noopener">{} JSON</a>
          <button class="btn" id="langToggle" type="button">EN / 中文</button>
          <button class="btn" id="themeToggle" type="button" aria-label="Toggle theme">🌓</button>
        </div>
      </div>
      <p class="subtitle" id="subtitleText"></p>
      <div class="trust-note" id="trustNote"></div>
    </div>
  </header>

  <section class="controls">
    <div class="wrap">
      <div class="search-row">
        <input id="searchInput" class="search-input" type="search" autocomplete="off">
        <select id="sortSelect" class="sort-select" aria-label="Sort">
          <option value="newest"></option>
          <option value="az"></option>
        </select>
      </div>
      <div class="pills" id="categoryPills"></div>
    </div>
  </section>

  <main class="wrap">
    <div class="meta-bar">
      <span id="resultCount">Loading…</span>
      <span id="updatedInfo">Updated: __LAST_DATE__</span>
    </div>
    <div class="grid" id="skillGrid"></div>
    <div class="load-more-wrap">
      <button class="load-more" id="loadMoreBtn" type="button" hidden></button>
    </div>
  </main>

  <footer>
    <div class="wrap">
      <span id="footerText"></span> ·
      <a href="__REPO_URL__/blob/main/wiki/Catalog.md" target="_blank" rel="noopener">Catalog.md</a> ·
      <a href="__REPO_URL__/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">Submit a Skill</a> ·
      <a href="__REPO_URL__/blob/main/LICENSE" target="_blank" rel="noopener">CC BY 4.0</a>
    </div>
  </footer>

  <script>
    var CATEGORIES = __CAT_META_JSON__;
    var LAST_DATE = "__LAST_DATE__";
    var I18N = {
      zh: {
        subtitle: "面向 Claude Code、Codex、Cursor、Gemini CLI 的人工精选 Agent Skills（SKILL.md）百科，每天 3 次从 X 挖掘增量更新，中英文创作者全覆盖。",
        trust: "🛡️ 每条收录均核验上游 GitHub 仓库与原帖来源（非安全审计担保，安装第三方 Skill 前请先自查 SKILL.md 与脚本）。",
        searchPlaceholder: "搜索技能名称、简介、标签、slug 或 GitHub 仓库…（如 blender / security / remotion / 小红书）",
        sortNewest: "按收录时间（最新优先）",
        sortAZ: "按名称（A → Z）",
        allCat: "全部",
        showing: function(n, total) { return "共匹配 " + n + " 条（总库 " + total + " 条）"; },
        updated: function(d) { return "最近更新：" + d + " · 每天 8:00 / 14:00 / 20:00 (UTC+8)"; },
        entryLink: "📄 条目详情",
        repoLink: "📦 上游仓库",
        postLink: "🔗 原帖",
        loadMore: function(rem) { return "加载更多（剩余 " + rem + " 条）"; },
        empty: "没有找到匹配的 Skill，试试换个关键词或切换分类。",
        footer: "Agent Skills Wiki — 逐条核验上游仓库的开放技能目录",
        langBtn: "English"
      },
      en: {
        subtitle: "Hand-picked, installable agent skills (SKILL.md) for Claude Code, Codex, Cursor & Gemini CLI — mined from X 3× daily, covering both English and Chinese creators.",
        trust: "🛡️ Each entry is checked against its upstream GitHub repo & source post (curated, not security-audited — always review SKILL.md and scripts before installing).",
        searchPlaceholder: "Search by name, summary, tag, slug, or GitHub repo… (e.g. blender, security, remotion, mcp)",
        sortNewest: "Newest first",
        sortAZ: "Name (A → Z)",
        allCat: "All",
        showing: function(n, total) { return "Showing " + n + " of " + total + " skills"; },
        updated: function(d) { return "Last updated: " + d + " · Scanned 3× daily (UTC+8)"; },
        entryLink: "📄 Entry",
        repoLink: "📦 Upstream Repo",
        postLink: "🔗 Source Post",
        loadMore: function(rem) { return "Load more (" + rem + " remaining)"; },
        empty: "No matching skills found. Try another keyword or clear the category filter.",
        footer: "Agent Skills Wiki — upstream-checked directory of installable agent skills",
        langBtn: "中文"
      }
    };

    var allSkills = [];
    var filtered = [];
    var activeCategory = "all";
    var query = "";
    var sortMode = "newest";
    var shown = 60;
    var PAGE_SIZE = 60;
    var lang = localStorage.getItem("asw_lang") || ((navigator.language || "").toLowerCase().indexOf("zh") === 0 ? "zh" : "en");

    function initTheme() {
      var saved = localStorage.getItem("asw_theme");
      var dark = saved ? saved === "dark" : window.matchMedia("(prefers-color-scheme: dark)").matches;
      document.documentElement.setAttribute("data-theme", dark ? "dark" : "light");
    }
    initTheme();

    document.getElementById("themeToggle").addEventListener("click", function() {
      var cur = document.documentElement.getAttribute("data-theme");
      var next = cur === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      localStorage.setItem("asw_theme", next);
    });

    document.getElementById("langToggle").addEventListener("click", function() {
      lang = lang === "zh" ? "en" : "zh";
      localStorage.setItem("asw_lang", lang);
      renderChrome();
      renderPills();
      renderGrid();
    });

    function esc(s) {
      return String(s || "").replace(/[&<>"']/g, function(c) {
        return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];
      });
    }

    function renderChrome() {
      var t = I18N[lang];
      document.documentElement.lang = lang === "zh" ? "zh-CN" : "en";
      document.getElementById("subtitleText").textContent = t.subtitle;
      document.getElementById("trustNote").textContent = t.trust;
      document.getElementById("searchInput").placeholder = t.searchPlaceholder;
      document.getElementById("sortSelect").options[0].textContent = t.sortNewest;
      document.getElementById("sortSelect").options[1].textContent = t.sortAZ;
      document.getElementById("updatedInfo").textContent = t.updated(LAST_DATE);
      document.getElementById("footerText").textContent = t.footer;
      document.getElementById("langToggle").textContent = t.langBtn;
    }

    function countForCategory(slug) {
      if (slug === "all") return allSkills.length;
      return allSkills.filter(function(s) { return (s.categories || [s.category]).indexOf(slug) !== -1; }).length;
    }

    function renderPills() {
      var t = I18N[lang];
      var box = document.getElementById("categoryPills");
      var items = [{ slug: "all", label: t.allCat + " (" + allSkills.length + ")", sec: false }];
      for (var i = 0; i < CATEGORIES.length; i++) {
        var c = CATEGORIES[i];
        var cnt = countForCategory(c.slug);
        items.push({
          slug: c.slug,
          label: c.icon + " " + (lang === "zh" ? c.zh : c.en) + " (" + cnt + ")",
          sec: c.slug === "security-and-vetting"
        });
      }
      box.innerHTML = items.map(function(it) {
        var cls = ["pill", it.sec ? "sec-highlight" : "", activeCategory === it.slug ? "active" : ""].filter(Boolean).join(" ");
        return '<button type="button" class="' + cls + '" data-cat="' + it.slug + '">' + esc(it.label) + '</button>';
      }).join("");
      box.querySelectorAll("button").forEach(function(btn) {
        btn.addEventListener("click", function() {
          activeCategory = btn.dataset.cat;
          shown = PAGE_SIZE;
          renderPills();
          applyFilter();
        });
      });
    }

    function applyFilter() {
      var q = query.trim().toLowerCase();
      var tokens = q ? q.split(/\s+/).filter(Boolean) : [];
      filtered = allSkills.filter(function(s) {
        if (activeCategory !== "all" && (s.categories || [s.category]).indexOf(activeCategory) === -1) return false;
        if (!tokens.length) return true;
        var hay = s._hay;
        return tokens.every(function(tk) { return hay.indexOf(tk) !== -1; });
      });
      if (sortMode === "az") {
        filtered.sort(function(a, b) { return a.name.localeCompare(b.name, undefined, { sensitivity: "base" }); });
      } else {
        filtered.sort(function(a, b) { return b.added_date.localeCompare(a.added_date) || a.slug.localeCompare(b.slug); });
      }
      renderGrid();
    }

    function renderGrid() {
      var t = I18N[lang];
      document.getElementById("resultCount").textContent = t.showing(filtered.length, allSkills.length);
      var grid = document.getElementById("skillGrid");
      var btn = document.getElementById("loadMoreBtn");
      if (!filtered.length) {
        grid.innerHTML = '<p style="grid-column:1/-1;color:var(--muted);padding:24px 0;">' + esc(t.empty) + '</p>';
        btn.hidden = true;
        return;
      }
      var slice = filtered.slice(0, shown);
      grid.innerHTML = slice.map(function(s) {
        var tags = (s.tags || []).slice(0, 5).map(function(tg) { return '<span class="tag">' + esc(tg) + '</span>'; }).join("");
        var repoHtml = s.upstream_repo
          ? '<a href="https://github.com/' + esc(s.upstream_repo) + '" target="_blank" rel="noopener">' + esc(t.repoLink) + '</a>'
          : "";
        var postHtml = s.source_url
          ? '<a href="' + esc(s.source_url) + '" target="_blank" rel="noopener">' + esc(t.postLink) + '</a>'
          : "";
        return '<article class="card">' +
          '<div class="card-head">' +
            '<a class="card-title" href="' + esc(s.github_url) + '" target="_blank" rel="noopener">' + esc(s.name) + '</a>' +
            '<span class="card-date">' + esc(s.added_date) + '</span>' +
          '</div>' +
          '<p class="card-summary">' + esc(s.summary) + '</p>' +
          '<div class="card-tags">' + tags + '</div>' +
          '<div class="card-links">' +
            '<a href="' + esc(s.github_url) + '" target="_blank" rel="noopener">' + esc(t.entryLink) + '</a>' +
            repoHtml + postHtml +
          '</div>' +
        '</article>';
      }).join("");

      var rem = filtered.length - slice.length;
      if (rem > 0) {
        btn.hidden = false;
        btn.textContent = t.loadMore(rem);
      } else {
        btn.hidden = true;
      }
    }

    document.getElementById("searchInput").addEventListener("input", function(e) {
      query = e.target.value;
      shown = PAGE_SIZE;
      applyFilter();
    });
    document.getElementById("sortSelect").addEventListener("change", function(e) {
      sortMode = e.target.value;
      shown = PAGE_SIZE;
      applyFilter();
    });
    document.getElementById("loadMoreBtn").addEventListener("click", function() {
      shown += PAGE_SIZE;
      renderGrid();
    });

    renderChrome();
    fetch("./index.json")
      .then(function(r) { return r.json(); })
      .then(function(data) {
        allSkills = data.map(function(s) {
          s._hay = (s.name + " " + s.summary + " " + s.slug + " " + (s.upstream_repo || "") + " " + (s.tags || []).join(" ")).toLowerCase();
          return s;
        });
        document.getElementById("totalBadge").textContent = allSkills.length + " skills";
        renderPills();
        applyFilter();
      })
      .catch(function(err) {
        document.getElementById("resultCount").textContent = "Failed to load index.json: " + err;
      });
  <\/script>
</body>
</html>
"""
    html_doc = (
        html_doc.replace("__TOTAL__", str(len(records)))
        .replace("__REPO_URL__", REPO_URL)
        .replace("__LAST_DATE__", last_date)
        .replace("__CAT_META_JSON__", cat_meta_json)
    )
    (DOCS_DIR / "index.html").write_text(html_doc, encoding="utf8")


def run_checks() -> int:
    errors: list[str] = []

    for fname, min_lines, min_bytes in [("README.md", 100, 6000), ("README.en.md", 100, 5000)]:
        p = ROOT / fname
        if not p.exists():
            errors.append(f"Missing {fname}")
            continue
        txt = p.read_text(encoding="utf8")
        n_lines = len(txt.splitlines())
        n_bytes = len(txt.encode("utf8"))
        if "## License" not in txt:
            errors.append(f"{fname} missing '## License' (possible truncation)")
        if "## ➕ Submit" not in txt:
            errors.append(f"{fname} missing '## ➕ Submit' (possible truncation)")
        if n_lines < min_lines or n_bytes < min_bytes:
            errors.append(f"{fname} too small ({n_lines} lines, {n_bytes} bytes; min {min_lines}/{min_bytes})")

    rows = parse_catalog()
    cat_slugs = [r["slug"] for r in rows]
    cat_set = set(cat_slugs)
    if len(cat_slugs) != len(cat_set):
        errors.append(f"Duplicate slugs in wiki/Catalog.md ({len(cat_slugs)} rows vs {len(cat_set)} unique)")

    entry_slugs = {p.stem for p in ENTRIES_DIR.glob("*.md")}
    missing_entries = cat_set - entry_slugs
    orphan_entries = entry_slugs - cat_set
    if missing_entries:
        errors.append(f"Broken Catalog links (missing entry files): {sorted(missing_entries)[:10]}")
    if orphan_entries:
        errors.append(f"Orphan entry files not in Catalog.md: {sorted(orphan_entries)[:10]}")

    for jp in [ROOT / "index.json", DOCS_DIR / "index.json"]:
        if not jp.exists():
            errors.append(f"Missing {jp.relative_to(ROOT)}")
        else:
            try:
                data = json.loads(jp.read_text(encoding="utf8"))
                if not isinstance(data, list) or len(data) != len(rows):
                    errors.append(f"{jp.relative_to(ROOT)} count mismatch")
            except Exception as exc:
                errors.append(f"Invalid JSON in {jp.relative_to(ROOT)}: {exc}")

    for fp in [ROOT / "feed.xml", DOCS_DIR / "feed.xml"]:
        if not fp.exists():
            errors.append(f"Missing {fp.relative_to(ROOT)}")
        else:
            try:
                ET.fromstring(fp.read_text(encoding="utf8"))
            except Exception as exc:
                errors.append(f"Invalid XML in {fp.relative_to(ROOT)}: {exc}")

    for req in [DOCS_DIR / "index.html", DOCS_DIR / ".nojekyll", CATEGORIES_DIR / "README.md"]:
        if not req.exists():
            errors.append(f"Missing {req.relative_to(ROOT)}")

    if errors:
        print("CHECK FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"CHECK PASSED: {len(rows)} skills verified, README.md & README.en.md intact, JSON/XML/Pages/Categories valid.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build and verify Agent Skills Wiki site & indexes.")
    parser.add_argument("--check", action="store_true", help="Run integrity checks only.")
    args = parser.parse_args()

    if args.check:
        return run_checks()

    records = build_records()
    write_index_json(records)
    cat_counts = write_categories(records)
    write_feed_xml(records)
    write_docs_site(records)

    print(f"Built artifacts for {len(records)} skills.")
    for slug, cnt in cat_counts.items():
        print(f"  - {slug}: {cnt}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
