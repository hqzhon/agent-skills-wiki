# Embedded-programming（STM32 固件代码生成与工程纪律技能 embed）

**Tags:** embedded, stm32, firmware, freertos, c, hardware, validation, chinese, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2132265670171820329) · 2026-12-14 08:05（Asia/Shanghai）
**Engagement:** 介绍帖 2 赞 / 2 收藏；仓库 [wdcjx/Embedded-programming](https://github.com/wdcjx/Embedded-programming) 85★，MIT。2026-10-18 建仓，最近推送 2026-12-12。

## When to use
要让 agent 编写、审查或排错 STM32 单片机代码、写外设驱动或集成 RTOS 时用。只管 STM32，其他平台不适用。

## What it does
- 四轨代码生成：SPL / HAL × 裸机 / FreeRTOS；默认 SPL，用户点名 HAL（CubeMX 等）时切 HAL 轨。
- 实测覆盖 F1 / F4 / L0 / WB，涉及 CAN、Modbus、以太网 LwIP、RTT、FOC、PID、低功耗 STOP、IAP / Bootloader、LVGL、BLE 等；F7 / H7 / G0 等新系列按 HAL 生成并声明未实测。
- 每次交付附引脚分配表和硬件接线表，并用 validator 做静态纪律检查（要求 VIOLATION 清零）。
- 文档 53 篇，沉淀 116 条实测坑。

## Recipe / links
- Repo: https://github.com/wdcjx/Embedded-programming
- 技能文件：[`SKILL.md`](https://github.com/wdcjx/Embedded-programming/blob/main/SKILL.md)（技能名 `embed`）
- 安装：`npx skills add wdcjx/Embedded-programming`

## Why it made the cut
有明确平台边界、分轨规则、交付物清单和静态检查器，references / scripts / templates 齐全，MIT。与已收录的 mcu-skills、STM32 AutoDebug 不是同一仓。
