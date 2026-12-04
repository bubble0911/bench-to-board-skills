# 来源卡｜示范：复用四线测量原理
来源：ADI [CN0510 官方设计及测试资料](https://www.analog.com/en/resources/reference-designs/circuits-from-the-lab/cn0510.html)，先读 Circuit Function 与 Circuit Evaluation，具体改图时记录下载版本和图号。
原设计解决：电池阻抗谱的交流激励与同步量测。本项目保留“端口电压和电流决定复阻抗”的原理。
不能直接移植：夹具、最低频、单节偏置和最高电流一变，输出余量、低频周期数和可达幅度就变。
待验证：在已知 R/RC、已知 OCV 等效负载上测实幅、相位与动态余量，再用真实电芯复核。
反例：开路电压能读到，但 Force 不通；不能把 OCV 当作四线交流路径的验证。
迁移时填写：原图/表｜已读正文/仅摘要｜本板保留/改变｜可被什么结果推翻｜数据/版号。
