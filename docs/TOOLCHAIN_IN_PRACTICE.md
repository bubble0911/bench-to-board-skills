# 当场判断：装到哪一步，就可以开始干活？

| 今天要做的事 | 人用的软件、Agent 用的接口 | 最便宜而有效的第一次检查 |
|---|---|---|
| 接手嘉立创原生图纸 | 嘉立创 EDA 专业版；若要通过 Agent 编辑，选社区 `easyeda` CLI＋daemon＋匹配的 Connector，或沿用工程已有的官方 API 网关。模块互斥指运行时，不意味着必须卸掉另一套。 | 在副本读一个已知元件、两个引脚和网络名，关图后再开；仅能列工程名不能证明能编辑图页。 |
| 离线处理项目格式 | `easyeda-eprj3` 配 `easyeda-pro-format-skill`；它们是格式知识与离线能力，不会让电脑突然拥有桌面控制。收到旧 .eprj2 时不要改后缀冒充新格式。 | 从格式输出回到对应专业版，核图页、原生网表、制造输出；失败先报格式或接口层。 |
| 审四通道 KiCad 图、核 4S 功放 | KiCad 对应大版本、CLI、符号封装库；要仿真再装 LTspice 与对应 TI 原厂模型。不必为此装嘉立创连接器。 | `kicad-cli sch export netlist --help` 确认子命令；从副本导出一次，对照半桥功放的真实封装引脚。解析 RC 网表只是试工具；验证工作点需要本机原厂宏模型与真实负载角。 |
| 手里只有 ESP32-S3 固件源码 | 对应的 ESP-IDF、随 SDK 管理的 Python、编译器、CMake、Ninja；在应用工程目录进入已导出的 IDF shell。没有板子也能编译。 | `idf.py --version` 后构建副本，核日志中的 target、版本与实际 app 镜像，不执行 flash。 |
| 复现“网页测完掉线” | 固件版本先不改。读既有事件、CSV、掉线后的历史记录；BLE 台架用 Bleak，串口用 pySerial，浏览器用相应 Web API。用本地回放时两种驱动都可不装。 | 看同一 run_id 的点数有没有连续增长、断开时是否保留历史、重连有没有重复点。通过回放只说明界面逻辑正确。 |
| 校准电池谱或检查 SOH | 已有 CSV/MPT：数据分析环境、同一电芯编号、原始单位；不需要 EC-Lab 或插板。只有要控制 SP-150 才用相应仪器、软件与许可。 | 用一个已知复数点核符号与单位，再比较同温度/SOC 的留出电芯；不把平移后的形状相似当绝对标定。 |

**例：**“我只审你发来的 KiCad 网络，不烧板。已发现 KiCad CLI；LTspice 还没在当前环境找到。读图现在就可以开始；要复算功放角点时，再从 ADI 的入口装模拟器、从 TI 的入口取 OPA564 对应模型。若你已装便携版，给 bin 目录即可，不用重装。”这是演示话术，不是对你机器的检测。

**三个不同名字**：[嘉立创官方专业版命令行](https://prodocs.easyeda.com/en/api/guide/cli.html)、[社区 easyeda-agent](https://github.com/zhoushoujianwork/easyeda-agent)、[官方 API Skill](https://github.com/easyeda/easyeda-api-skill)。三者不能靠装一个同名包互相替代。商城供货、厂家模型、封装库和 Agent 插件也各有自己的版本。准备好只等于能开工。
