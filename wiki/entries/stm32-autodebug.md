# STM32 AutoDebug Universal Kit（闭环编译、烧录、上板验证）

**Tags:** embedded, stm32, keil, debugging, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2128848131320091069) · 2026-12-04 21:45（Asia/Shanghai）
**Engagement:** 介绍帖 194 赞 / 172 收藏；仓库 [TaoCosmo-Dev/STM32_AutoDebug_Universal_Kit](https://github.com/TaoCosmo-Dev/STM32_AutoDebug_Universal_Kit) 现 73★，MIT。

## When to use
在 **Windows** 上用 Keil 给 STM32 写固件，希望编码 agent 自己编译、经 SWD 烧录、用串口令牌判定是否通过，并在崩溃时把故障定位到源码行时用。它补的是执行反馈，不是板级引脚手册；与已收录的 [mcu-skills](mcu-skills.md)（一块板一个知识技能）互补。需要本机 Keil、兼容的调试器（如 ST-Link）和串口。

## What it does
把编译、烧录、实机验证和崩溃归因做成命令行工具链，用退出码和结构化日志交付结果。判定标准是硬性证据：编译 0 Error、烧录成功、串口出现通过令牌，三者同时成立才算通过。崩溃时经 SWD 读 CFSR/BFAR 等寄存器，对照 `.axf` 反查到文件和行号。

技能在 [`skills/stm32-autodebug/SKILL.md`](https://github.com/TaoCosmo-Dev/STM32_AutoDebug_Universal_Kit/blob/main/skills/stm32-autodebug/SKILL.md)。`setup_env` 会把它装到 `~/.agents/skills` 和 `~/.claude/skills`。缺少晶振、引脚等会影响正确性的参数时，技能要求代理先向你确认。

## Recipe / links
- Repo: https://github.com/TaoCosmo-Dev/STM32_AutoDebug_Universal_Kit（73★，MIT）
- 技能：https://github.com/TaoCosmo-Dev/STM32_AutoDebug_Universal_Kit/blob/main/skills/stm32-autodebug/SKILL.md
- 安装（Windows）：
  ```
  git clone https://github.com/TaoCosmo-Dev/STM32_AutoDebug_Universal_Kit.git
  cd STM32_AutoDebug_Universal_Kit
  ```
  然后双击 `setup_env.bat`，或 `powershell -ExecutionPolicy Bypass -File setup_env.ps1`。
- 懒人安装提示见同一对话里的跟帖：https://x.com/CommunismHaruh1/status/2128848165466243416

## Why it made the cut
介绍帖互动很高，仓库有完整可加载技能、安装脚本和闭环验收标准，场景与已有板级知识包不同。这是可复用的嵌入式反馈回路，不是「帮我写一段 STM32 代码」。
