# VBOT 大头 DEV：掌握 Agent-Native 机器人开发 —— 开发者文档库总纲与直播讲义

> **定位**：面向具身智能极客、机器人创客、高校科研团队，以及 **AI Coding Agent**（Claude Code / Codex / Cursor）的全景入门与实战指南。
> **教学范式**：*“案例先导 ➔ 双脑地基 ➔ Agent-Native 编排 ➔ 硬件改装 ➔ 分层排障”* —— 人类极客直播讲授与大模型机器自动路由双驱动。
> **唯一官方事实源**：[VitaDynamics/vbot-lab](https://github.com/VitaDynamics/vbot-lab)（开发分支 `release/V1.6.0`，正式快照 tag `Rel/V1.6.0`）。本仓库是教学导读层，接口字段、Schema、命令与参数的最终依据一律以 vbot-lab 对应文件为准。
> **基准版本**：机器人应用 **V1.6.0-15 / V1.6.0-17**（`foot_quadruped`）｜ SDK Release **edu-sdk-2026.10.31** ｜ 通信主干：**Aorta (Zenoh)** 原生总线（48 条开放路由 + 25 个 service + RCP action）+ ROS 2 Humble 设备本机 bridge 兼容子集（Domain 178）。
>
> **🌐 网页版教程（GitHub Pages）**：仓库根目录 [`index.html`](index.html) 即课程首页，发布地址 [https://00make.github.io/vbot-docs/](https://00make.github.io/vbot-docs/)。5 个模块目录下既有 Markdown 源文档，也有对应 `index.html` 与 `lesson_XX.html` 网页课页。

## 🔗 三大官方入口

| 入口 | 地址 | 用途 |
| :--- | :--- | :--- |
| **官方开发工作区 vbot-lab** | [github.com/VitaDynamics/vbot-lab](https://github.com/VitaDynamics/vbot-lab) | Skills / 能力索引 / Aorta Python & C++ SDK / Schema / Recipes / Blueprints / URDF |
| **开发者社区** | [forum.vbot.cn](https://forum.vbot.cn/) | 帮助反馈 / 技能开发与 AI Agent / 灵感与建议；技术支持邮箱 `vbot-edu@vbot.cn`（附 SN，勿公开） |
| **DDC 2026 一小时实战工作坊** | [4.3 工作坊蓝图](04-hardware-recipes/4.3-hackathon-blueprints.md#-ddc-2026-一小时实战工作坊蓝图) | 主线必做：自定义舞蹈编排 + 本地音频/离线语音控制；进阶：Web AR 金币游戏 / 语音点餐 MCP |

---

## 🗺️ 文档库 5 大核心功能模块架构

```
vbot-docs/
├── README.md                          # 📖 文档库全局总览、直播讲义路线图与学习总纲
├── AGENTS.md                          # 🤖 Coding Agent 任务路由表与安全约束规约
├── CLAUDE.md                          # ⚡ Claude Code 规则配置与执行指令入口
├── catalog/
│   └── capabilities.json              # 📋 20 项能力结构化索引（与 vbot-lab 全量同步）
├── assets/                            # 🖼️ 自包含媒体资产（图片 + 演示视频 + 官方图纸，≤25MB）
│
├── 01-getting-started/                # 🚀【模块一】快速开始与第一公里
│   ├── 1.0-vbot-dev-overview.md       # 走进 VBOT 大头 DEV（产品全景、S100P、消费版 vs DEV、官方演示视频）
│   ├── 1.1-unboxing-and-network.md    # 开箱与网络（有线静态 IP、Vbot App Wi-Fi 配网、SSH 免密与设备环境）
│   └── 1.2-hello-world-motion.md      # Hello World：官方 recipes 自检 → 只读状态 → 站起/趴下安全流程
│
├── 02-architecture-comm/              # 🔌【模块二】架构拓扑与通信机制
│   ├── 2.1-dual-brain-architecture.md # 双脑分工（计算板 vs 网关板）、wlan0 边界与 URDF 关节
│   ├── 2.2-zenoh-and-ros2-bridge.md   # Aorta 48 路由全景、FlatBuffers/aorta_msgs 与 Python/C++ SDK 接入
│   └── 2.3-dev-environment-setup.md   # 开发容器、五步部署法、AI Coding 工作流、Viewer/Foxglove 联调
│
├── 03-embodied-agent/                 # 🧠【模块三】运控、感知与多模态 Agent
│   ├── 3.1-motion-control-and-rcp.md  # RCP DAG 编排：编舞调节奏、表情灯效并发、摸头互动
│   ├── 3.2-perception-data-streams.md # 相机/点云/IMU、检测与 17 点骨骼（logit→sigmoid）、SLAM、Web 桥接
│   └── 3.3-ai-native-multimodal.md    # ASR/TTS/本地 PCM、离线语音控制、HTTP MCP 与设备 Skill 注入
│
├── 04-hardware-recipes/               # 🛠️【模块四】硬件改装与标杆案例库
│   ├── 4.1-specs-and-constraints.md   # 规格与约束：官方传感器参数、兼容矩阵、URDF、算力隔离
│   ├── 4.2-hardware-modifications.md  # 官方背部孔位图纸、机械臂转接板 CAD、外挂算力板
│   └── 4.3-hackathon-blueprints.md    # 6 大黑客松案例 + health-monitor 官方样板 + DDC 2026 工作坊蓝图
│
└── 05-diagnostics-faq/                # 🩺【模块五】故障诊断与安全指南
    ├── 5.1-four-layer-diagnostics.md  # 官方四层只读诊断（inventory/sdk/device/sample）+ 现场 FAQ
    └── 5.2-safety-and-guardrails.md   # 物理急停至上、有界控制铁律、vbot 用户 flock 开机自启动
```

---

## 🎯 5 大核心功能模块深度导读

| 模块 | 核心内容 | 人类开发者目标（直播教学要点） | AI Agent 协作与规约要点 |
| :--- | :--- | :--- | :--- |
| **[01 快速开始](01-getting-started/1.0-vbot-dev-overview.md)** | 大头 DEV 产品全景、S100P 128 TOPS、消费版 vs DEV（入口差异）、有线静态 IP `192.168.126.100/24`、App Wi-Fi 配网、SSH 免密、官方 recipes 站起/趴下 | **15 分钟消解软硬件畏难情绪，让机器狗安全迈出物理第一步** | 接口以 vbot-lab 为准；运动脚本带 `--execute` + `--confirm-motion`，站起用 `set_run_mode`、趴下用 `SAFE_LAYDOWN_SEQUENCE` |
| **[02 架构拓扑](02-architecture-comm/2.1-dual-brain-architecture.md)** | 双脑分工（计算板 `192.168.126.2` / 网关板 `192.168.127.10`）、Aorta 主干 vs ROS 本机 bridge、开发容器与五步部署、Skills 工作流 | 搞清为什么电脑 ROS 2 收不到数据、为什么 Linux 里没有 wlan0 | ROS bridge 仅设备本机（Domain 178）；电脑侧用 Aorta SDK；构建/预览在容器，运行在设备 vbot shell |
| **[03 具身智能](03-embodied-agent/3.1-motion-control-and-rcp.md)** | RCP DAG（预设 + 自定义图）、编舞节奏控制、四大资源库、感知流、ASR/TTS/PCM、HTTP MCP 端到端接入 | 掌握声光屏表情并发编排；给狗接上“耳朵嘴巴和工具手” | 唯一控制方；关键点 confidence 是 logit 须稳定 sigmoid；MCP 按 mcp-config/http-mcp 契约 |
| **[04 硬件改装](04-hardware-recipes/4.1-specs-and-constraints.md)** | 官方传感器规格、兼容矩阵、URDF、背部孔位 4×M4 与转接板 CAD、6 大黑客松案例、工作坊蓝图 | 照官方图纸做无损转接；从真实获奖项目学架构与取舍 | 高负载推理 `taskset` 绑核（工程建议）；电池内置固定安装，电量走 `/bms_state` |
| **[05 诊断与安全](05-diagnostics-faq/5.1-four-layer-diagnostics.md)** | 官方分层诊断工具、症状对照表、应用错误 JSON、物理急停、flock 自启动 | 从第一个失败步骤定位根因，不盲目重启 | 只读、显式、不自动修复；自启动以 vbot 身份、待命监听、绝不开机盲动 |

---

## 🎙️ 直播讲义与极客教学心法

1. **先看神仙打架与产品全景**（从 [4.3 黑客松标杆案例](04-hardware-recipes/4.3-hackathon-blueprints.md) 或 [1.0 大头 DEV 全景](01-getting-started/1.0-vbot-dev-overview.md) 切入）：播放官方家庭场景演示视频（喂猫、开窗帘、收纳玩具、操作洗衣机），再展示戴护士帽的聆灵陪诊、做下犬式的伽伽狗，迅速激发多巴胺；
2. **直击底层根基**（[01 快速开始](01-getting-started/1.1-unboxing-and-network.md) + [02 架构拓扑](02-architecture-comm/2.1-dual-brain-architecture.md)）：双脑比喻 + Aorta 48 路由全景；
3. **迈向具身跃迁**（[03 具身智能](03-embodied-agent/3.1-motion-control-and-rcp.md)）：RCP DAG 编舞 + 离线语音控制 + MCP 工具接入；
4. **守牢工程底线**（[4.1 硬件约束](04-hardware-recipes/4.1-specs-and-constraints.md) + [05 诊断安全](05-diagnostics-faq/5.1-four-layer-diagnostics.md)）：算力隔离、有界控制、物理急停与自启动防呆。

---

## 📸 嵌入的高清图片资产索引

- **外观与仿真**：
  - ![VBOT 大头 DEV 四足机器人](assets/01-brand-hardware/vbot-dog-dev.jpg)
  - ![VBOT 机器狗机身特写](assets/01-brand-hardware/vbot-dog-photo-1.jpg)
  - ![Vbot Viewer 在线模型编辑器](assets/02-simulation/vbot-viewer-editor.jpg)
- **官方图纸**：
  - ![有线连接官方示意](assets/08-official-diagrams/wired-connection.jpg)
  - ![机械臂转接板安装示意](assets/08-official-diagrams/arm-installation.jpg)
- **LinBot 聆灵陪诊**：
  - ![去医院找聆灵大头特写](assets/04-cases-linbot/04-demo-去医院找聆灵大头特写.jpg)
  - ![智能药篮与视觉哨兵系统](assets/04-cases-linbot/04-demo-智能药篮与视觉哨兵系统.jpg)
  - ![找零零团队与聆灵展台实拍](assets/04-cases-linbot/04-photo-找零零团队与聆灵展台实拍.jpg)
- **YogaGo 伽伽狗**：
  - ![为什么做一只瑜伽机器狗](assets/05-cases-yogago/03-cover-为什么做一只瑜伽机器狗.jpg)
  - ![伽伽狗现场下犬式动作演示](assets/05-cases-yogago/03-action-伽伽狗现场下犬式动作演示.jpg)
- **牛来芭比潮玩机甲**：
  - ![当四足机器人穿上3D打印外壳](assets/06-cases-moobie/05-cover-当四足机器人穿上3D打印外壳.jpg)
  - ![大模型情绪计算与动作执行五大环节技术架构](assets/06-cases-moobie/05-diagram-大模型情绪计算与动作执行五大环节技术架构.jpg)
- **开发与协作**：
  - ![她的视界多体协作](assets/07-cases-other/02-photo-她的视界多体协作.jpg)
  - ![SSH 初始配置](assets/03-dev-env/ssh-access-init.jpg)

---

## 🤖 AI Agent（Claude Code / Codex / Cursor）使用规约

AI 编程助手协助开发时，严格遵守 [AGENTS.md](AGENTS.md) 与 [catalog/capabilities.json](catalog/capabilities.json)（与 vbot-lab 全量同步）：

1. **事实第一**：先查能力索引确认能力与接口，再读 vbot-lab 对应接口文档与 `schemas/`，严禁凭空构造话题名/路由名/字段；
2. **优先加载官方 Skills**：`vbot-dev-setup` / `vbot-app-dev` / `vbot-diagnose`（Claude Code 经 `.claude/skills/`，Codex 经 `.agents/skills/`）；
3. **离线安全优先**：默认预览模式，`--execute` + `--confirm-motion`（运动）/ `--consent`（音视频）显式确认才操作硬件；队列 16、超时 (0,120]、按 `req_id` 匹配终态；
4. **算力隔离与硬件红线**：高负载推理建议 `taskset -c 2-7` 为运控留核心；电池内置固定安装，严禁生成取下电池或替换整块电池类操作；板端无 root/sudo。
