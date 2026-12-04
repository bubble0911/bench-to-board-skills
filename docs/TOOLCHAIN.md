# 工具与安装来源：先选工作，再装软件

第一次接手，请 Agent 先把当前环节的「已发现、缺少、需人工确认、可选」说给人听；不要只默读。不要因可选插件缺失阻塞分析。不在自检时配对、烧录、下单、改库或部署。

[外部 Skills：逐项来源、固定提交与取用目录](EXTERNAL_SKILLS.md) · [只读诊断入口](../skills/bench-toolchain-setup/SKILL.md)

**常见选择**：拿到 .eprj2/.eprj 的工程先用相配的专业版和其原生导出；离线 .eprj3 路线不是随意改扩展名。已有 API 网关的工程选 easyeda-api；使用社区 daemon 选 easyeda，别叠两套连接器。KiCad 工程直接选 kicad。只分析已导出的电池谱，选 data，不必安装 EDA、EC-Lab 或碰板子。

## 第一次接手／读工程 · start

- **[Python 3.9+](https://www.python.org/downloads/)**：使用项目已有解释器；ESP-IDF 走它的导出环境，数据分析另建 venv。 **验：**打印 sys.executable 与版本；本仓库示例只需标准库。
- **[Git](https://git-scm.com/downloads)**（按需）：取版本库时安装；只读教材可直接下载 ZIP。 **验：**git --version；核对工程根与实际提交。
- **[ripgrep](https://github.com/BurntSushi/ripgrep/releases)**（按需）：大型历史记录检索选用；也可用 PowerShell Select-String。 **验：**rg --version；在一份测试文本中找已知网名。
- **[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell)**（按需）：仅当复用 .ps1 时需要；Windows 自带 Windows PowerShell 或装 PowerShell 7。 **验：**查看 $PSVersionTable；保留项目脚本对版本和编码的约定。

对应 Skills：brainstorming、codebase-onboarding、knowledge-ops、manage-pcba-program、plan-electronic-product。

## 嘉立创原生图纸（桌面+Connector 路线） · easyeda

- **[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell)**（按需）：仅当复用 .ps1 时需要；Windows 自带 Windows PowerShell 或装 PowerShell 7。 **验：**查看 $PSVersionTable；保留项目脚本对版本和编码的约定。
- **[嘉立创 EDA 专业版 / EasyEDA Pro](https://pro.lceda.cn/)**：用专业版而非标准版，和工程格式、扩展版本配套。 **验：**在副本中冷开真实图页，在原生界面导出网表；仅找到 EXE 不等于图纸能打开。
- **[easyeda CLI ＋ daemon](https://github.com/zhoushoujianwork/easyeda-agent)**：从仓库 Releases / quick-start 装匹配 CLI；第三方 easyeda 并非厂商 easyeda-pro。 **验：**easyeda --version、--help；在示例工程读元件/端点，再核原生导出。
- **[EDA Agent Connector (.eext)](https://github.com/zhoushoujianwork/easyeda-agent/blob/main/docs/quick-start.md)**：在专业版扩展管理器装与 CLI/daemon 匹配的包；只连接自己的测试项目。 **验：**桌面扩展在线且 CLI 的只读请求返回正确工程和图页。
- **[easyeda-pro 厂商命令行](https://prodocs.easyeda.com/en/api/guide/cli.html)**（按需）：看当前安装版是否提供需要的厂商子命令；不要把桌面 EXE 当作社区 daemon。 **验：**以该版帮助中的子命令读一个测试工程。

对应 Skills：computer-use、design-and-review-circuit、easyeda-agent、easyeda-repo-lookup、easyeda-repo-maintain、schematic-humanizer。

## 已有 EasyEDA API 网关的旧工程 · easyeda-api

- **[嘉立创 EDA 专业版 / EasyEDA Pro](https://pro.lceda.cn/)**：用专业版而非标准版，和工程格式、扩展版本配套。 **验：**在副本中冷开真实图页，在原生界面导出网表；仅找到 EXE 不等于图纸能打开。
- **[easyeda-pro 厂商命令行](https://prodocs.easyeda.com/en/api/guide/cli.html)**（按需）：看当前安装版是否提供需要的厂商子命令；不要把桌面 EXE 当作社区 daemon。 **验：**以该版帮助中的子命令读一个测试工程。
- **[Node.js / npm](https://nodejs.org/en/download)**：按项目 package.json 与锁文件选 LTS；旧 API 网关按该发行版要求。 **验：**node --version 和 npm --version；本地测试页用开发服务器打开。
- **[EasyEDA API 网关 / 桌面扩展](https://github.com/easyeda/easyeda-api-skill)**：按对应提交的说明安装桌面桥与 Node 依赖；旧项目曾用 npm run server，先看该版 scripts。默认不同时跑两套桥。 **验：**在原生桌面副本读取一个已知物理管脚，冷开复核。

对应 Skills：easyeda-api、easyeda-schematic-net-fanout。

## 离线解析或生成 EasyEDA Pro 文件 · easyeda-file

- **[Python 3.9+](https://www.python.org/downloads/)**：使用项目已有解释器；ESP-IDF 走它的导出环境，数据分析另建 venv。 **验：**打印 sys.executable 与版本；本仓库示例只需标准库。
- **[嘉立创 EDA 专业版 / EasyEDA Pro](https://pro.lceda.cn/)**：用专业版而非标准版，和工程格式、扩展版本配套。 **验：**在副本中冷开真实图页，在原生界面导出网表；仅找到 EXE 不等于图纸能打开。

对应 Skills：easyeda-eprj3、easyeda-pro-format-skill。

## KiCad 原理图、PCB 与制造输出 · kicad

- **[Git](https://git-scm.com/downloads)**（按需）：取版本库时安装；只读教材可直接下载 ZIP。 **验：**git --version；核对工程根与实际提交。
- **[KiCad（项目原生大版本）＋ kicad-cli](https://www.kicad.org/download/)**：历史四通道用 KiCad 10；使用同一套符号、封装库和 CLI；不要让新版覆写唯一工程。 **验：**kicad-cli version；sch export netlist 与 sch erc 指向独立输出，再逐芯片比物理端点。
- **[GerbView 与 KiCad 库](https://docs.kicad.org/)**：随 KiCad 安装 GerbView、符号、封装；需要 3D 对结构时才装相应 3D 库。 **验：**从交付压缩包重开铜层、钻孔、阻焊及板框。
- **[pcbnew / KiCad 自带 Python](https://dev-docs.kicad.org/en/apis-and-binding/)**（按需）：若旧脚本 import pcbnew，使用与原生 KiCad 匹配的内置 Python/绑定，不从同名 PyPI 包推断可用。 **验：**在工程副本读板，比较网数、层栈及 footprint UUID。
- **[JLC DFM／制造商工艺检查](https://jlcpcb.com/)**（按需）：用板厂当期规则，以真实 Gerber/钻孔做可制造性回读。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[Freerouting](https://github.com/freerouting/freerouting)**（按需）：出现在历史讨论中；不作为布线验收或替代手工逐网布线的默认工具。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[easyeda2kicad](https://github.com/uPesy/easyeda2kicad.py)**（按需）：若需要转换器件再用；转换后核 symbol pin→footprint pad→手册。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。

对应 Skills：design-and-review-circuit、emc、jlcpcb、kicad、pcb-layout-review、release-pcba-fabrication、schematic-humanizer。

## 电路仿真与模型 · sim

- **[LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html)**：装原厂 Windows 桌面版；历史采用 LTspice -b 与独立目录。 **验：**用已知 RC 网络批跑，再核实际工程的 .log 和 .meas；理想 RC 不能签核功放环路。
- **[TI / ADI 器件原厂 SPICE 模型](https://www.ti.com/product/OPA564)**：按具体 MPN 和模型方言下载；例 OPA564 与 OPAx189，核 .SUBCKT 名、引脚顺序、版本、再分发许可。 **验：**模型名须出现在实际运行网表；检查限幅、饱和或扰动对照，不以收敛代替正确。
- **[ngspice](https://ngspice.sourceforge.io/download.html)**（按需）：使用开源兼容网表时选；不能把加密 PSpice 模型当通用库。 **验：**ngspice -b 对独立测试网表生成预期结果。
- **[QSPICE](https://www.qorvo.com/design-hub/calculators-simulation/qspice)**（按需）：项目特定对照分支；按 Qorvo 版工具与模型说明安装。 **验：**同输入、同负载比较波形；记录能读的模型方言。
- **[PSpice for TI / Cadence PSpice](https://www.ti.com/tool/PSPICE-FOR-TI)**（按需）：遇到指定模型时再装并确认授权。历史 A13 有准备好的工程，不能据此写成已原生运行。 **验：**拿到该引擎本身的日志和 .meas，不能拿 LTspice 日志替代。
- **[PyLTSpice / spicelib](https://pyltspice.readthedocs.io/)**（按需）：批量仿真、读取 .raw；C 盘大文件不重复复制。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。

对应 Skills：datasheets、design-and-review-circuit、spice。

## 选型、询价与 SMT · parts

- **[Python 3.9+](https://www.python.org/downloads/)**：使用项目已有解释器；ESP-IDF 走它的导出环境，数据分析另建 venv。 **验：**打印 sys.executable 与版本；本仓库示例只需标准库。
- **[立创商城 / 嘉立创贴片库与原厂手册](https://www.szlcsc.com/)**：不必为报价安装客户端；按 MPN、封装、立创编号，分别查商城库存与 SMT 当批可用料。 **验：**同一天回读单价、阶梯、MOQ/倍数、板外件；未询到的单列。
- **[PyMuPDF / pypdf](https://pypdf.readthedocs.io/)**（按需）：按任务选文本抽取或渲染器；原厂修订、页码需回到原文。检测只查 pypdf。 **验：**抽一页引脚表对照人工可读原页；OCR 不足要标明。
- **[JLC DFM／制造商工艺检查](https://jlcpcb.com/)**（按需）：用板厂当期规则，以真实 Gerber/钻孔做可制造性回读。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[easyeda2kicad](https://github.com/uPesy/easyeda2kicad.py)**（按需）：若需要转换器件再用；转换后核 symbol pin→footprint pad→手册。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。

对应 Skills：bom、datasheets、digikey、element14、jlcpcb、lcsc、mouser、operate-jlcpcb-order、pcbway、qualify-pcba-sourcing、release-pcba-fabrication。

## ESP32-S3 编译和有线维护 · firmware

- **[Python 3.9+](https://www.python.org/downloads/)**：使用项目已有解释器；ESP-IDF 走它的导出环境，数据分析另建 venv。 **验：**打印 sys.executable 与版本；本仓库示例只需标准库。
- **[Git](https://git-scm.com/downloads)**（按需）：取版本库时安装；只读教材可直接下载 ZIP。 **验：**git --version；核对工程根与实际提交。
- **[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell)**（按需）：仅当复用 .ps1 时需要；Windows 自带 Windows PowerShell 或装 PowerShell 7。 **验：**查看 $PSVersionTable；保留项目脚本对版本和编码的约定。
- **[Espressif ESP-IDF / idf.py](https://docs.espressif.com/projects/esp-idf/en/v5.5.2/esp32s3/get-started/index.html)**：复现该项目用 ESP-IDF 5.5.2 ESP32-S3 环境，先运行该安装的 export 脚本。 **验：**idf.py --version；编译项目副本并审查 target、分区与镜像，初次接手不烧录。
- **[Xtensa GCC/GDB、CMake 与 Ninja](https://docs.espressif.com/projects/esp-idf/en/v5.5.2/esp32s3/api-guides/tools/idf-tools.html)**：跟随 ESP-IDF 工具清单，不混用系统 GCC；同时查看 cmake、ninja。 **验：**在 IDF shell 核 GCC、CMake、Ninja 的路径/版本与构建日志 target。
- **[esptool / IDF Monitor](https://docs.espressif.com/projects/esptool/en/latest/esp32s3/)**（按需）：优先使用 IDF 管理的 Python 与 esptool，IDF Monitor 随 SDK；单独分析主机不必装整套 SDK。 **验：**同一解释器执行 python -m esptool --help；查询帮助不需要板子。
- **[OpenOCD + ESP USB JTAG](https://docs.espressif.com/projects/esp-idf/en/v5.5.2/esp32s3/api-guides/jtag-debugging/)**（按需）：需要调试硬件时才按 ESP-IDF 对应版本安装，另核接线与驱动。 **验：**用 --version 验安装；电路未确认时不要 attach。
- **[Analog Devices AD5940/AD5941 参考固件](https://github.com/analogdevicesinc/ad5940lib)**（按需）：确实沿用 AD5941 的单通道板才依赖；换做外置 DAC/ADC 的四通道不能照搬。 **验：**核 SPI 读写、寄存器定义与当前实际芯片。
- **[ESP-IDF otatool.py](https://docs.espressif.com/projects/esp-idf/en/v5.5.2/esp32s3/api-reference/system/ota.html)**（按需）：按项目分区和固件版本阅读；环境检测不操作 otadata。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[STM32CubeIDE / CubeProgrammer](https://www.st.com/en/development-tools/stm32cubeide.html)**（按需）：只在改为 STM32 的独立硬件分支选；沿用 ESP32-S3 不装此套。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。

对应 Skills：codebase-onboarding、diagnosing-bugs、systematic-debugging。

## 台架 USB/BLE、诊断及更新 · bench

- **[Python 3.9+](https://www.python.org/downloads/)**：使用项目已有解释器；ESP-IDF 走它的导出环境，数据分析另建 venv。 **验：**打印 sys.executable 与版本；本仓库示例只需标准库。
- **[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell)**（按需）：仅当复用 .ps1 时需要；Windows 自带 Windows PowerShell 或装 PowerShell 7。 **验：**查看 $PSVersionTable；保留项目脚本对版本和编码的约定。
- **[esptool / IDF Monitor](https://docs.espressif.com/projects/esptool/en/latest/esp32s3/)**（按需）：优先使用 IDF 管理的 Python 与 esptool，IDF Monitor 随 SDK；单独分析主机不必装整套 SDK。 **验：**同一解释器执行 python -m esptool --help；查询帮助不需要板子。
- **[OpenOCD + ESP USB JTAG](https://docs.espressif.com/projects/esp-idf/en/v5.5.2/esp32s3/api-guides/jtag-debugging/)**（按需）：需要调试硬件时才按 ESP-IDF 对应版本安装，另核接线与驱动。 **验：**用 --version 验安装；电路未确认时不要 attach。
- **[pySerial](https://pyserial.readthedocs.io/)**：在运行主机脚本的 venv 装 pyserial；导入名 serial，不要装同名 serial 项目。 **验：**在当前 venv 读发行版本；真正枚举、握手由台架步骤另做。
- **[Bleak / 系统 BLE 后端](https://bleak.readthedocs.io/)**：Windows 用系统 WinRT 与蓝牙适配器。电脑量测脚本在自己的 venv 装 bleak。 **验：**先查包版本；随后用获准的只读 HELLO/STATUS 实证，系统显示已配对不等于 GATT 已连。
- **[串口/USB 驱动、数据线、BLE 适配器](https://docs.espressif.com/projects/esp-idf/en/v5.5.2/esp32s3/get-started/establish-serial-connection.html)**：只为板上实际的原生 USB 或桥芯片装对应官方驱动；确认是数据线。 **验：**台架时按 VID/PID/板标识辨认目标；本次环境自检不访问串口。
- **[BioLogic EC-Lab / SP-150](https://www.biologic.net/)**（按需）：只有操控对照设备时才用厂家软件与许可；阅读已有 CSV/MPT 不要求安装。 **验：**真实编号、SOC、温度和采样条件一致才作成对精度对照。
- **[nRF Connect for Mobile（可选的独立 GATT 客户端）](https://www.nordicsemi.com/Products/Development-tools/nRF-Connect-for-mobile)**（按需）：只在区分广播、GATT 服务与网页适配问题时选；它不能证明产品网页能连。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[万用表、示波器、限流电源和四线标准件](https://www.tek.com/en/products/oscilloscopes)**（按需）：按测点的带宽、量程、输入接地选择；离线回放不要求实体设备。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。

对应 Skills：diagnosing-bugs、investigate-first、systematic-debugging。

## 电脑／手机量测台 · web

- **[Python 3.9+](https://www.python.org/downloads/)**：使用项目已有解释器；ESP-IDF 走它的导出环境，数据分析另建 venv。 **验：**打印 sys.executable 与版本；本仓库示例只需标准库。
- **[Git](https://git-scm.com/downloads)**（按需）：取版本库时安装；只读教材可直接下载 ZIP。 **验：**git --version；核对工程根与实际提交。
- **[Node.js / npm](https://nodejs.org/en/download)**：按项目 package.json 与锁文件选 LTS；旧 API 网关按该发行版要求。 **验：**node --version 和 npm --version；本地测试页用开发服务器打开。
- **[前台浏览器 Web Bluetooth / Web Serial](https://developer.chrome.com/docs/capabilities/bluetooth)**：按目标手机与桌面分别验证；两者不是可用 npm 安装的硬件驱动。不要把 PC 转发演示认作手机直连。 **验：**在安全上下文检测 navigator.bluetooth/serial 和用户手势；配对、断电续传用目标真机验。
- **[Playwright 与相配浏览器](https://playwright.dev/)**（按需）：跟随项目 Python 或 Node 栈安装相配浏览器；不为静态阅读强装。此检测只发现 Python 发行包，Node 项目需看锁文件。 **验：**本地模拟断连验证进度/CSV；不会证明真实蓝牙配对。
- **[nRF Connect for Mobile（可选的独立 GATT 客户端）](https://www.nordicsemi.com/Products/Development-tools/nRF-Connect-for-mobile)**（按需）：只在区分广播、GATT 服务与网页适配问题时选；它不能证明产品网页能连。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[Vite / Node 网页项目](https://vite.dev/guide/)**（按需）：有 package-lock 和对应 scripts 的工程才装 npm 依赖；无构建静态页不需要。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[Python 本地 HTTP 服务](https://docs.python.org/3/library/http.server.html)**（按需）：已有 Python 时无需另装；台架本地调试限制在回环地址。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[Android Studio / Android SDK](https://developer.android.com/studio)**（按需）：原生安卓 BLE 客户端路线才需要，不是网页或台架工具的前置。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[Xcode / Core Bluetooth](https://developer.apple.com/xcode/)**（按需）：为 iOS 原生直连路线准备；需兼容的 macOS，Windows 端不能冒充真机测试。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[容器工具 Docker](https://docs.docker.com/get-started/)**（按需）：只在项目自带容器时选；桌面 EDA 和 USB 驱动不靠容器获得。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。

对应 Skills：browse、browser、browser-qa、computer-use、design-html、frontend-design-direction、landing-page-design、sites。

## 阻抗标定、DRT 与 SOH · data

- **[Python 3.9+](https://www.python.org/downloads/)**：使用项目已有解释器；ESP-IDF 走它的导出环境，数据分析另建 venv。 **验：**打印 sys.executable 与版本；本仓库示例只需标准库。
- **[SciPy](https://scipy.org/install/)**：在数据分析 venv 固定版本，与原始频率、复数符号、单位一并保存。 **验：**对已知 RC/合成谱回放；DRT 正则化和分辨率不得从绘图倒推出。
- **[NumPy](https://numpy.org/install/)**：分析环境安装；纯 CSV 阅读不强制。 **验：**核版本，用人算的单点验证复数及相位。
- **[pandas](https://pandas.pydata.org/getting_started.html)**（按需）：读取多来源 CSV/MPT 时按需使用，保留导出的原列。 **验：**确认频率/实虚部单位、错列或缺测不会被填成零。
- **[Matplotlib](https://matplotlib.org/stable/install/)**（按需）：需要输出 Nyquist / Bode / DRT 图时安装。 **验：**核 Re、−Im 的轴、长宽比和图例，并回读导出。
- **[BioLogic EC-Lab / SP-150](https://www.biologic.net/)**（按需）：只有操控对照设备时才用厂家软件与许可；阅读已有 CSV/MPT 不要求安装。 **验：**真实编号、SOC、温度和采样条件一致才作成对精度对照。
- **[Origin / OriginPro（EditaPlot 的可编辑 OPJU 路线）](https://www.originlab.com/)**（按需）：沿用 EditaPlot 生成真正 OPJU 时，须另有 Windows 与可用的 Origin 许可，并按上游方法配置 Python 连接；只作静态图可用 Matplotlib。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[SQLite / Python sqlite3](https://sqlite.org/download.html)**（按需）：优先用 Python 标准库只读打开历史库副本；不要求另装 sqlite3.exe。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[LiteRT for Microcontrollers、XGBoost、ONNX](https://github.com/tensorflow/tflite-micro)**（按需）：按真实模型格式选用，桌面训练/转换和板上推理分开；检查模型、内存及真板预测。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[MATLAB / 可替代的数值分析](https://www.mathworks.com/products/matlab.html)**（按需）：有 .m 代码或需对照验证才用；Python 足够时不要求许可证。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。

对应 Skills：editaplot。

## 可打印夹具与结构 · fixture

- **[Python 3.9+](https://www.python.org/downloads/)**：使用项目已有解释器；ESP-IDF 走它的导出环境，数据分析另建 venv。 **验：**打印 sys.executable 与版本；本仓库示例只需标准库。
- **[Bambu Studio](https://bambulab.com/en/download/studio)**：与打印机/PETG 项目参数相配，直接读 3MF；不用自动发送打印。 **验：**核喷嘴、打印板、单位与孤岛，试片实装是另一级验证。
- **[Blender](https://www.blender.org/download/)**（按需）：需要编辑/检查网格时使用；参数几何优先保留原建模路径。 **验：**验证封闭、单位、与原底座接口及活动行程。
- **[CadQuery/OCP](https://cadquery.readthedocs.io/)**（按需）：仅在源脚本使用时复现其独立环境；替代 OpenSCAD 的流程不是必装项。 **验：**导出 STEP/STL 后量一处已知直径。
- **[OpenSCAD](https://openscad.org/downloads.html)**（按需）：打开 .scad 源时选用；和网格编辑器不是一回事。 **验：**从参数生成试配件并核尺寸。
- **[trimesh / manifold3d / Shapely](https://trimesh.org/install.html)**（按需）：按所用布尔引擎装相应库；首项存在不代表其他后端均存在。 **验：**布尔运算后查 watertight、体积和独立壳，不用仅靠渲染。
- **[FreeCAD](https://www.freecad.org/downloads.php)**（按需）：需要读特定 STEP/FCStd 或做几何校核时选。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[ezdxf](https://ezdxf.readthedocs.io/)**（按需）：有 DXF 外形或夹具加工图才用。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。

对应 Skills：blender-assembly-structure、blender-direct-surface-modeling、blender-geometry-validation。

## 图表、可编辑文档与交接 · handoff

- **[Python 3.9+](https://www.python.org/downloads/)**：使用项目已有解释器；ESP-IDF 走它的导出环境，数据分析另建 venv。 **验：**打印 sys.executable 与版本；本仓库示例只需标准库。
- **[ripgrep](https://github.com/BurntSushi/ripgrep/releases)**（按需）：大型历史记录检索选用；也可用 PowerShell Select-String。 **验：**rg --version；在一份测试文本中找已知网名。
- **[GitHub CLI](https://cli.github.com/)**（按需）：只有发布、Release 或 PR 才需要；普通读仓无需登录。 **验：**gh --version；版本检查不发布。
- **[Matplotlib](https://matplotlib.org/stable/install/)**（按需）：需要输出 Nyquist / Bode / DRT 图时安装。 **验：**核 Re、−Im 的轴、长宽比和图例，并回读导出。
- **[python-docx / python-pptx / openpyxl / Pillow](https://python-docx.readthedocs.io/)**（按需）：依交付格式选对应包，不是电路设计前置；Office/LibreOffice 用于原生回读。 **验：**在目标应用打开抽查版心、公式、图层与链接；检测只查首项。
- **[PyMuPDF / pypdf](https://pypdf.readthedocs.io/)**（按需）：按任务选文本抽取或渲染器；原厂修订、页码需回到原文。检测只查 pypdf。 **验：**抽一页引脚表对照人工可读原页；OCR 不足要标明。
- **[Origin / OriginPro（EditaPlot 的可编辑 OPJU 路线）](https://www.originlab.com/)**（按需）：沿用 EditaPlot 生成真正 OPJU 时，须另有 Windows 与可用的 Origin 许可，并按上游方法配置 Python 连接；只作静态图可用 Matplotlib。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[Inkscape](https://inkscape.org/release/)**（按需）：需要核矢量工程图时选。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[7-Zip / Zstandard](https://www.7-zip.org/)**（按需）：ZIP 可用标准库；.zst 历史归档可用对应 zstd 读器；不要求新装解压软件。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[Git LFS](https://git-lfs.com/)**（按需）：只在源仓使用 LFS 时安装，收到指针不等于收到 PDF 或二进制。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。
- **[Office / LibreOffice / Pandoc](https://www.libreoffice.org/download/download-libreoffice/)**（按需）：按目标编辑器/转换格式选一个。实际打开交付文件，不靠生成器日志猜版式。 **验：**先查看命令/帮助或打开已知样例；核输出与本项目原生路径一致。

对应 Skills：academic-humanizer、context-save、documents、editaplot、GordenSuperPPTSkill、humanizer-zh、imagegen、knowledge-ops、presentations、story-to-native-slides。

## 安装一个外部 Skill，不动搭档已有配置

1. 从上面的逐项来源打开固定提交。入口在仓库根目录时读安装说明（只拷对应 Skill 的必需资源，不要把整个多用途仓库当 Skill）。否则取表里 SKILL.md 所在的完整子目录，包括 scripts / assets。
2. 让搭档先查看来源、许可和脚本。复制到 Agent 已配置的项目级技能目录；有同名目录则停下，给新版本独立目录或让搭档决定。若使用已安装的 skill-installer，可按该客户端帮助传入对应 repo、提交与子目录，不猜全局位置。
3. 核 frontmatter 的 name，而不是凭上游文件夹猜。刷新客户端后用一张测试图纸核验：原理图读回两个真实管脚；仿真重算已知 RC；布线回看实际铺铜。发现工具不是确立工程结论。

[按手里的工程选工具：嘉立创、KiCad、ESP32、台架、校准六个例子](TOOLCHAIN_IN_PRACTICE.md)。

## 最小安装例子

- **有项目的 requirements.txt / 锁文件**，优先按该版本复现。只有做 USB/BLE 主机、没有既定环境时，可在项目中新建环境：Windows 运行 `py -3 -m venv .venv`，用 `.venv\Scripts\python -m pip install pyserial bleak`。这是给人选择的安装步骤，自检不会执行。
- **EasyEDA**：先装专业版；再按选定的社区 CLI 或官方 API 工作流从其固定仓库取得配套扩展、脚本和资源。原生 GUI 独立画图、导网表不要求有 Agent 插件；CLI 找不到工程要核桌面连接，不能靠重复安装 SDK。
- **安装第三方 Skill**：以 `aklofas/kicad-happy` 的 `skills/spice` 为例。去外部来源表点击对应固定提交，下载该提交源码，取 `skills/spice` 整个目录（连随附资源），放到工程中宿主认可的 `.agents/skills/spice/`。例如表里 `easyeda-agent` 位于 `.agents/skills/easyeda-agent`，并不在仓库根；`easyeda-eprj3` 与格式说明是两个不同包。可以只拿需要的模块。
- **需要 Origin 可编辑图或图片转 PPT**：EditaPlot 的 OPJU 路线另需 Windows 与 Origin/OriginPro；GordenSuperPPTSkill 的完整链另依赖同仓 `GordenImagePPTGen`、`GordenImage2PPTX`。不做这些交付就不用安装它们。
