# HTML Canvas（本地可交互 HTML 原型对比画布与坐标批注反馈 Agent Skill）

**Tags:** frontend, ui, prototyping, canvas, feedback, design-iteration, zero-dependency, skill
**Source:** [@banxing_Nox](https://x.com/banxing_Nox/status/2135220919782223904) · 2026-12-22 11:48（Asia/Shanghai）
**Engagement:** ❤️5 🔁0 🔖2。仓库 [tt-a1i/html-canvas](https://github.com/tt-a1i/html-canvas)（251★ / 18 forks，MIT）。

## When to use
用编程 Agent 做前端界面迭代时，厌倦了「新方案覆盖旧版本、切七八个标签页对比、靠大段文字描述局部修改却把原布局改崩」的循环时加载。

## What it does
- **多版本实时交互画布**：让 Agent 将不同界面方案输出为同目录下的独立 HTML 文件，本地一条命令像 Figma 一样平铺展示；每张卡片都是可真实点击、输入的活页面。
- **状态标记与元素级定位批注**：直接在画布上为各版本标记采纳/保留/弃用，并在具体元素旁贴上精确批注（如「取 B 版的快捷键、B 版的选中行样式和 D 版的浮动面板」）。
- **结构化 `feedback.md` 闭环回传**：自动导出带文件路径与相对坐标的 `feedback.md`，配合仓库自带的 Agent Skill 让编程 Agent 精准拼合下一版界面；无需构建、零运行时依赖，附带离线体验包。

## Recipe / links
- Repo: https://github.com/tt-a1i/html-canvas（251★ / 18 forks，MIT）

## Why it made the cut
251★、MIT 开源、零依赖，用「本地可交互画布 + 坐标化 `feedback.md` + 内置 Skill」精准解决 AI 写前端多方案对比与局部融合的核心痛点。
