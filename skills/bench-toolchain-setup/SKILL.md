---
name: bench-toolchain-setup
description: 第一次读取本仓库、单独收到任一硬件 Skill、切换 EDA 或台架环境、找不到烧录/仿真/诊断工具时，先向人显式报告适用安装项，再开展实质工程。只读自检不安装和不碰板子。
---

# 第一次接手：把缺什么说给搭档听

**【开工前工具链提示】先向人显示这条提示，不要在内部读完就略过。** 选当前工作路线；一个人只做 KiCad 图纸，就不要让他为网页、模型或打印装一堆东西。同一环境、同一组工具不用每轮重复。

1. 有工程文件时，先认格式、程序版本、目标板和要交的东西。无工程、纯讨论或只拆文献时也可显示一句「本次不需要额外工程软件」并直接做事。
2. 在本目录执行 `python -B scripts/doctor.py --list`；例如 `python -B scripts/doctor.py --profile easyeda`，或 `--profile kicad --profile sim`。命令只读本地目录和包元数据，不联网、不启动 EDA、不扫描设备。
3. 对人说明「正在做什么；已发现什么；缺什么或待人工确认；从哪里装；装完怎样确认」。如果不能运行，读 [工具清单](https://github.com/bubble0911/bench-to-board-skills/blob/main/docs/TOOLCHAIN.md) 给人工步骤，不要宣称检测过。需要安装时由搭档决定；对话中的授权不能扩展到实板写入。
4. 现成工具能交付还是要试一次：KiCad 导出一个已知管脚；嘉立创原生冷开并回读网表；仿真核一个有解析解的电路；固件在副本构建；BLE 的包存在与目标板已连接是两件事。与本工程无关的门槛可以删。

**工位边我会追问：**“如果他今天只有这一个 Skill、装的不是我那台电脑，能不能看完这一条，就知道下一步装什么、从哪儿装、怎么证明好用了？” [查每个外部 Skill 的仓库、固定提交与目录](https://github.com/bubble0911/bench-to-board-skills/blob/main/docs/EXTERNAL_SKILLS.md)。
