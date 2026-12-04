# Bench to Board · 从工作台到可用仪器

我把做便携式电池阻抗仪时最值得传下来的东西，整理成这套人和 AI 都能用的工程 Skills：**人说清希望拿起它做什么，AI 拿出能被推翻的设计，两边用同一份证据决定下一步。** 不要求你照我的电路做，也不要求每次开会、派工或跑遍所有检查。

**先带走一个判断内核，18 个专项按需拿。** [工位边的搭档](skills/bench-coengineer/SKILL.md) 管的是遇到分叉时怎么判断；[七条短约定](skills/bench-coengineer/assets/COENGINEER.md)可以贴进自己的项目；[五道陌生题](docs/PARTNER_AGENT_TRIAL.md)用来检验这些习惯有没有真的迁移。

**第一次拿到这套东西：** [十分钟上手](docs/START_HERE.md) · [可直接贴给 Agent 的协作约定](docs/AGENT_WORKING_AGREEMENT.md) · [完整演练：桌上四通道仪器](docs/DEMO_WALKTHROUGH.md) · [团队自测题](docs/CLINIC.md)

### 按眼下的问题拿，不按目录打卡

| 当前要解决的问题 | 交给下游的东西 |
|---|---|
| [从拿到仪器那一刻倒推需求](skills/bench-project-compass/SKILL.md) | 开箱剧本、必须项与可权衡项 |
| [把书、帖子与参考板变成设计依据](skills/bench-reference-transfer/SKILL.md) | 来源卡、适用条件与反例 |
| [把功能预算到电源、通道和引脚](skills/bench-architecture-budget/SKILL.md) | 模式、电流、热与 IO 预算 |
| [画得懂也接得对的原理图](skills/bench-schematic-design/SKILL.md) | 人读的原理图与机器读的端点 |
| [用有判别力的仿真选择电路](skills/bench-spice-validation/SKILL.md) | 角点、负控和台架的证明边界 |
| [能买对、装得上、算得清的 BOM](skills/bench-parts-procurement/SKILL.md) | 实物商品、起订量与板外采购 |
| [先把回路摆短：四层板的布局](skills/bench-pcb-placement/SKILL.md) | 先摆接口与回路，再试布难线 |
| [逐网布线、实铜回流与局部返工](skills/bench-pcb-routing/SKILL.md) | 按网施工；检查实填回流 |
| [投板、SMT 和实装不是一个状态](skills/bench-fab-assembly/SKILL.md) | 工艺订单、装配与到板状态 |
| [把每次拿表都用在能分辨原因的地方](skills/bench-bringup-diagnosis/SKILL.md) | 一次可判别的表测或 A/B |
| [把激励、采样、切断写成状态机](skills/bench-firmware-timing/SKILL.md) | 时序、争用、分级重试 |
| [可回退的有线烧录和 OTA](skills/bench-field-update/SKILL.md) | 有线/OTA 范围、回退和设备读回 |
| [按钮、USB、蓝牙与网页共用一套测量语义](skills/bench-transport-workbench/SKILL.md) | 按键→采集→手机→历史→CSV |
| [把绝对标定、历史对照和图形平移分开](skills/bench-calibration-data/SKILL.md) | DC、AC、经验拟合、可视化 |
| [缩短扫频但不偷走有效观测时间](skills/bench-sweep-optimization/SKILL.md) | 重复开销、多音与准确度 |
| [谱、DRT 和板内 SOH 的证据分层](skills/bench-model-inference/SKILL.md) | DRT、推理适用域与容量真值 |
| [夹具、外壳和探针的实物试配](skills/bench-fixture-fit/SKILL.md) | 装配公差、试片和接触重复性 |
| [让独立审查和交接改变下一步决定](skills/bench-review-handoff/SKILL.md) | 对照、裁决和下一位负责人的材料 |

### 安装和试跑

下载或克隆本仓库；没有 Agent 的同事直接把页面当工作卡也行。每个 `skills/bench-…/` 都是独立目录，含 `SKILL.md` 和配套样例。复制所需目录到**自己使用的 Agent 能发现的项目级技能目录**即可。无需全局配置，也不用上传组内资料。Python 工具仅用标准库（3.9+）。

```sh
python tools/install.py
python tools/install.py --target "./.agents/skills" bench-coengineer bench-pcb-placement bench-pcb-routing
# 上一条只预览；确认是自己的目标项目后，重复命令并加 --apply。已有同名目录不覆盖。
python -B tests/test_workflow.py
```

组内学习包独立分发；公开 Skills 即使没有该包也能单独使用。开源部分使用 [MIT](LICENSE)；参考文献和厂商资料见[来源与使用边界](docs/SOURCES.md)，不在本仓库许可证之内。
