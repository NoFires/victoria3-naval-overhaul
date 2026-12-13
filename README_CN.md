[English](README.md) | [简体中文](README_CN.md)

# 铁与蒸汽：海军大修 Iron & Steam: Naval Overhaul `[早期测试版 v0.2.10]`

[![Steam Workshop](https://img.shields.io/badge/Steam%20Workshop-3726415174-1b2838?logo=steam)](https://steamcommunity.com/sharedfiles/filedetails/?id=3726415174&l=schinese)
[![Victoria 3](https://img.shields.io/badge/Victoria%203-1.15.*-blue)](https://store.steampowered.com/app/529340)
[![Multiplayer](https://img.shields.io/badge/Multiplayer-Synchronized-brightgreen)](#版本信息)

> **⚠ 早期测试版说明（v0.2.10）：**当前仍处于早期测试阶段，核心海战改动、10 槽舰船设计器、相关事件与模组联动已实装，长线平衡仍在持续调整，欢迎反馈 Bug 或平衡建议。

**《铁与蒸汽：海军大修》**是面向 **Victoria 3（`1.15.*`）** 的海军系统大修 Mod，调整了海上探测、接敌规模、舰船改装、破交封锁与海军 AI。

**加载顺序：**建议置于基础框架 Mod（如 Community Mod Framework）之后、大型全面修改 Mod 之前；与 **[海军条约拓展](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)** 及 **[我们的海：海洋主权](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)** 在任意加载顺序下兼容。

---

## 开源与反馈

- **GitHub 仓库**：<https://github.com/NoFires/victoria3-naval-overhaul>
- 欢迎提交 Issue、平衡讨论或 Pull Request（仓库内附 `sim_overhaul.py --assert-mode` 供协作者自测）。

---

## 兼容性说明

- 对海军法案、海军任务、AI 策略与海战接敌规模公式采用增量注入（`INJECT:` / `TRY_INJECT:`）和定向替换（`REPLACE:`）。
- 修改了基础舰种定义、改装槽位、老兵等级以及舰船设计器弹窗（`gui/ship_designer_popup.gui`），会与同样重做舰船设计器 UI 或整包替换原版舰种的 Mod 冲突。
- 与 **[海军条约拓展](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)** 及 **[我们的海：海洋主权](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)** 无硬前置依赖，同时启用时自动开启联动效果。

---

## 当前版本内容（`v0.2.10`）

### 海上探测与海战接敌规模
- 根据双方舰队规模、探测和可见度计算参战数，侦察系数在 0.65 至 1.5 倍之间。
- 双方各有至少 30 艘可参战舰艇时，由海军将领指挥的主力舰队可获得混编加成。战列舰与屏卫舰中占比较低的一类超过 10% 后，基础参战数逐步增加。两类各占至少 30% 时达到 +20%。驱逐舰和鱼雷艇驱逐舰也计入屏卫舰。纯战列舰编队无法获得这项加成。
- 调整海军任务的索敌与隐蔽修正：护航、巡逻与拦截侧重侦察，破交袭扰侧重隐蔽与突袭效率。
- 调整舰船老兵成长，使老练舰队在持续作战、整备恢复与索敌方面更具优势。

### 10 槽舰船设计器与舰种克制
- 船只设计器扩展为 **6 个核心槽位**（船体结构、装甲、主炮、副炮武装、动力推进、续航里程）+ **4 个战术功能槽位**（火控侦察、损管生存、特种武装/防空反潜、续航支援），支持模板克制属性预览与未解锁科技角标提示。
- 新增早中期船体与副炮模块，并加入 **19 种战术功能配件**：包铜船底、装甲撞角、装甲司令塔、航行补给装置、火控雷达、侦察水上飞机、声呐套件、高炮指挥仪、损管中心、鱼雷发射管、自动装弹机、眩晕迷彩、潜艇通气管、水听器阵列、装甲弹药库、附加燃料舱、扫雷具、条约轻量化焊结构与无线电水文测绘。
- 高级配件附带可见度、补给消耗或战略物资（无线电、石油、橡胶）代价，避免全槽位无脑拉满。
- 明确舰种克制关系（**主力舰 ↔ 潜艇 / 鱼雷艇 ↔ 屏卫驱逐舰 ↔ 速射轻巡洋舰**），并为全部 22 个舰种配置了开箱即用的**默认蓝图**。

### 战略海战与 AI 舰船设计
- 提高海军封锁、沿海炮击与破交袭扰对经济及补给网的影响。
- 调整四项海军法案（商业海军、青年学派、专业海军、外交海军），新增海战战场环境、临海宿敌海军军备竞赛日志（含舰队实力横幅、政令卡片与多种结局）及 1836–1936 年海军事件。
- 提高 AI 舰船设计复杂度上限，结合军费、债务、战时需求与市场供需调整配件权重，并引导主要海军强国在和平时期将主力舰队部署于本土近海、由轻型分队兼顾海外驻防。

### 模组联动
- **联动 [海军条约拓展](https://steamcommunity.com/sharedfiles/filedetails/?id=3838936983)**：主力舰与巡洋舰受真实吨位限额约束后，10 槽改装需要在单舰质量与舰队规模之间权衡；解锁「条约轻量化焊结构」改装（含海防舰、水机母舰与航母），逾限或受制裁的 AI 会暂停新建计吨战舰，免计配额的驱逐舰与潜艇成为重要反制手段。
- **联动 [我们的海：海洋主权](https://steamcommunity.com/sharedfiles/filedetails/?id=3854945281)**：稳控主权一级主航道可在战时维系舰队士气并解锁二/三级远洋海权加成（舰队封存或遭海约孤立制裁期间失效），「无线电水文测绘」改装助益航道索敌，《潜艇议定书》与主航道格局亦会影响海战环境。

---

## 版本信息

- **当前版本**：`v0.2.10`（早期测试版）
- **支持语言**：简体中文、English
- **联机支持**：支持多人联机同步
- **游戏版本**：Victoria 3 **`1.15.*`**（已适配 `1.15.3`）
- **Steam 创意工坊**：<https://steamcommunity.com/sharedfiles/filedetails/?id=3726415174>
- **GitHub 仓库**：<https://github.com/NoFires/victoria3-naval-overhaul>
