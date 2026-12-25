# frontend-backend-design-sync（从前端原型提取设计规范并逐模块对接后端真实接口）

**Tags:** frontend, backend, design-system, ui, integration, claude-code, codex, skill
**Source:** [@wang_JRRR](https://x.com/wang_JRRR/status/2135622471005192478) · 2026-12-23 14:24（Asia/Shanghai）
**Engagement:** ❤️2 🔁1 🔖0。仓库 [RRR7777777/frontend-backend-design-sync](https://github.com/RRR7777777/frontend-backend-design-sync)。

## When to use
已经有了高保真前端原型，需要让 Codex、Claude Code 或 Antigravity 接入已有后端真实 API，但担心 AI 在联调过程中顺手改坏按钮圆角、间距和原有布局样式时使用。

## What it does
- **先锁定设计规范**：在动业务代码前，先从前端原型中提取设计系统与视觉约束，作为后续联调不可破坏的护栏。
- **逐模块接入真实数据**：按页面模块分步替换 Mock 数据为真实后端接口，降低一次性大改带来的样式回归风险。
- **接口缺口显式确认**：当原型存在某个功能入口（如「导出」按钮）而后端尚无对应接口时，不擅自删改或伪造，而是先询问开发者应删除、隐藏还是保留占位。

## Recipe / links
- Repo: https://github.com/RRR7777777/frontend-backend-design-sync
- 支持 Codex、Claude Code 与 Antigravity，可直接安装：
  ```bash
  npx skills add RRR7777777/frontend-backend-design-sync
  ```

## Why it made the cut
把“原型转生产联调”中极易发生的样式漂移与隐式删功能问题沉淀成了明确的先提取规范、后逐模块对齐的工作流，非常贴合实际全栈开发痛点。
