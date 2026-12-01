# VBOT 开发者文档库 Agent 路由规约 (AGENTS.md)

本文件专为 **AI Coding Agent**（Claude Code、Codex、Cursor 等）编写。执行任何用户指令前，请严格遵守以下任务路由规则与安全准则。

> **唯一官方事实源**：[VitaDynamics/vbot-lab](https://github.com/VitaDynamics/vbot-lab)。
> 本仓库是教学导读层；接口字段、Schema、命令与参数的最终依据一律以 `vbot-lab` 对应文件为准。
> 生成代码前，优先加载 `vbot-lab` 内置的 `.claude/skills/`（Claude Code）或 `.agents/skills/`（Codex）
> 与 [catalog/capabilities.json](catalog/capabilities.json)（与 `vbot-lab/catalog/capabilities.json` 全量同步）。

---

## 🤖 第一步：加载 vbot-lab 官方 Skills 与能力索引

```bash
git clone https://github.com/VitaDynamics/vbot-lab.git &&
cd vbot-lab &&
git checkout release/V1.6.0
```

| Coding Agent | 项目指令 | Skill 发现入口 | 显式调用示例 |
| :--- | :--- | :--- | :--- |
| Claude Code | `CLAUDE.md`（导入 `AGENTS.md`） | `.claude/skills/` → `skills/` | `/vbot-dev-setup` |
| Codex | `AGENTS.md` | `.agents/skills/` → `skills/` | `$vbot-dev-setup` |

三个官方 Skill（同一份内容源，位于 `skills/`）：

| Skill | 用途 |
| :--- | :--- |
| `vbot-dev-setup` | 本地只读环境清点、开发容器复用、Python 打包部署与首次只读收数 |
| `vbot-app-dev` | 基于能力索引与 `templates/` 应用模板开发/扩展 Python/C++ 应用 |
| `vbot-diagnose` | 显式分层只读诊断（inventory / sdk / device / sample），不自动修复 |

在自己的应用仓库中工作时，只把需要的 Skill 目录软链接进应用仓库的 `.claude/skills/` 或 `.agents/skills/`，
不要整目录替换，也不要只复制 `SKILL.md`（会丢失同版本的能力索引与工具）。详见 `vbot-lab/docs/agents/README.zh-CN.md`。

---

## 🧭 任务路由表 (Task Routing Table)

根据用户的开发目标，先读本仓库对应教程页，再跳转 `vbot-lab` 事实源核对字段。**严禁凭空臆造 Topic 名称或 Service 结构**：

| 用户任务意图 | 本仓库教程 | vbot-lab 事实源 | 能力 ID（capabilities.json） |
| :--- | :--- | :--- | :--- |
| 了解 VBOT 大头 DEV 产品全景、S100P 算力、消费版 vs DEV 对比 | [1.0 产品全景](01-getting-started/1.0-vbot-dev-overview.md) | `docs/robots/foot_quadruped/README.zh-CN.md`、`docs/hardware/quadruped-common/sensors.zh-CN.md` | — |
| 开箱、有线/Wi-Fi 连接、配静态 IP、SSH 免密 | [1.1 开箱与网络](01-getting-started/1.1-unboxing-and-network.md) | `docs/robots/quadruped-common/connection.zh-CN.md`、`docs/getting-started/device-environment.zh-CN.md` | `device.environment.check` |
| 第一个程序：自检、只读状态、站起/趴下 | [1.2 Hello World](01-getting-started/1.2-hello-world-motion.md) | `recipes/device-info/`、`recipes/subscribe-state/`、`recipes/locomotion/`、`docs/interfaces/locomotion.zh-CN.md` | `robot.device-info`、`robot.state.subscribe`、`robot.locomotion` |
| 双脑结构、计算板与网关板分工 | [2.1 双脑架构](02-architecture-comm/2.1-dual-brain-architecture.md) | `docs/overview/README.zh-CN.md`、`docs/robots/quadruped-common/connection.zh-CN.md` | — |
| Aorta 与 ROS 2 接口映射、收不到数据 | [2.2 Aorta 与 ROS 2](02-architecture-comm/2.2-zenoh-and-ros2-bridge.md) | `docs/interfaces/aorta-ros2.zh-CN.md`、`schemas/README.zh-CN.md`、`packages/aorta/` | `device.interfaces.discover`、`robot.service.call` |
| 开发容器、Bazel 构建、Python 部署、AI Coding 工作流 | [2.3 开发环境](02-architecture-comm/2.3-dev-environment-setup.md) | `docs/development/README.zh-CN.md`、`docs/development/python-deployment.zh-CN.md`、`docs/development/offline-build.zh-CN.md`、`docker/README.zh-CN.md` | `development.environment.check` |
| RCP 动作编排、预设调用、声光表情并发、调节奏 | [3.1 RCP 编排](03-embodied-agent/3.1-motion-control-and-rcp.md) | `docs/guides/rcp-dag.zh-CN.md`、`docs/guides/rcp-presets.zh-CN.md`、`docs/interfaces/rcp-commands.zh-CN.md`、`docs/resources/` | `robot.rcp` |
| 相机、点云、IMU、目标检测、人体关键点、建图定位 | [3.2 感知数据流](03-embodied-agent/3.2-perception-data-streams.md) | `docs/interfaces/cameras.zh-CN.md`、`docs/interfaces/perception.zh-CN.md`、`docs/interfaces/sensors.zh-CN.md`、`docs/guides/mapping-localization.zh-CN.md` | `robot.cameras`、`robot.perception`、`robot.sensors`、`robot.slam.mapping-localization` |
| 语音识别订阅、TTS 播报、本地 PCM 播放、外部 MCP 接入 | [3.3 语音与 MCP](03-embodied-agent/3.3-ai-native-multimodal.md) | `docs/interfaces/audio.zh-CN.md`、`docs/interfaces/agent/mcp-config.zh-CN.md`、`docs/interfaces/agent/http-mcp.zh-CN.md`、`docs/interfaces/agent/content-api.zh-CN.md` | `robot.audio`、`device.agent.mcp-config`、`device.agent.http-mcp`、`device.agent.content` |
| 耳灯、表情屏、系统状态、OTA 版本 | [3.1 RCP 编排](03-embodied-agent/3.1-motion-control-and-rcp.md) | `docs/interfaces/system-peripherals.zh-CN.md`、`recipes/system-peripherals/` | `robot.system-peripherals` |
| 负载、供电、传感器参数、版本兼容矩阵、URDF 模型 | [4.1 规格与约束](04-hardware-recipes/4.1-specs-and-constraints.md) | `docs/hardware/quadruped-common/sensors.zh-CN.md`、`docs/compatibility.zh-CN.md`、`assets/robots/foot_quadruped/README.zh-CN.md` | — |
| 背部安装孔位、机械臂转接板 CAD、外挂改装 | [4.2 硬件改装](04-hardware-recipes/4.2-hardware-modifications.md) | `docs/hardware/quadruped-common/back-mounting.zh-CN.md` 及其 `assets/back-mounting/` | — |
| 黑客松案例、官方生产级应用样板、工作坊蓝图 | [4.3 案例与蓝图](04-hardware-recipes/4.3-hackathon-blueprints.md) | `blueprints/health-monitor/README.zh-CN.md`、`templates/README.zh-CN.md` | `robot.health.monitor` |
| 报错排查、分层诊断、FAQ | [5.1 分层排障](05-diagnostics-faq/5.1-four-layer-diagnostics.md) | `docs/troubleshooting/README.zh-CN.md`、`docs/development/diagnostics.zh-CN.md`、`tools/diagnose.py` | `development.diagnostics` |
| 开机自启动、急停、安全规约 | [5.2 安全与自启动](05-diagnostics-faq/5.2-safety-and-guardrails.md) | `docs/guides/user-autostart.zh-CN.md`、`docs/guides/control-paths.zh-CN.md`、`SECURITY.zh-CN.md` | `device.application.autostart` |

---

## ⚠️ 事实与边界准则 (Facts & Safety Guardrails)

1. **版本基准**：
   - 适配机器人应用版本为 **V1.6.0-15、V1.6.0-17**（`foot_quadruped`），由 `vbot-lab/catalog/robots/foot_quadruped.json` 的 `supported_application_versions` 明确列出；默认配套 `V1.6.0-17`。不推断未列出版本或连续范围兼容。
   - SDK Release：**edu-sdk-2026.10.31**（`aorta-sdk`/`aorta-msgs`/`vbot-edu-msgs` 均为 `2026.10.20`，`flatbuffers 25.12.19`；C++ ABI 13）。开发分支 `release/V1.6.0`，正式快照 tag `Rel/V1.6.0`。
   - 通信主干为 **Aorta (Zenoh)** 原生总线（48 条开放路由：44 订阅输出 + 4 控制输入，另有 25 个 service 与 RCP action）；ROS 2 Humble 为**设备本机** bridge 兼容子集（Domain 178，`ROS_LOCALHOST_ONLY=1`，不支持电脑远程 DDS 直连）。
   - 当前发布对象仅 `foot_quadruped`；`wheel_quadruped` / `foot_humanoid` 未开放，共用硬件参数不代表软件兼容。

2. **权限与产品口径（易错点）**：
   - DEV 开发版提供 `ssh vbot@192.168.126.2` 的**普通用户**终端，当前固件**未开放 root / sudo**。严禁生成依赖板端 `sudo` 的指令（`apt` 装系统包、`ip link set can0 up`、加载内核模块、启停系统服务）。确有需求时，放到外接上位机或向官方申请支持。
   - **大头消费版不是功能残缺版**：2 自由度头部、互动液晶屏、表情与语音大模型均已具备。对比表述只把差异落在“是否开放开发者入口、能伸多深”。
   - **电池为内置动力锂电池（固定安装）**：严禁生成或保留任何“取下电池 / 拆电池断电”的操作指引；电量通过 `/bms_state` 读取，急停使用硬件电源键/急停开关与软件停止流程。

3. **控制接口真实性**：
   - 底盘速度控制：Aorta `/locomotion/velocity_command`（`aorta.topic.navigation.Twist`）↔ ROS 2 `/vel_cmd`（`geometry_msgs/msg/Twist`）。ROS bridge 提供单写者占用、输入校验与输入中断超时保护（会话结束发送终止零指令）；直接 Aorta 发布者不自动继承这些保护。
   - 站起用 `/locomotion/set_run_mode`（`MANUAL=0`、`target_state=1`、`traction_user_param.is_user_param=false`）；趴下/安全停止用 `/locomotion/lowlevel_action`（`SAFE_LAYDOWN_SEQUENCE=4` / `SAFE_STOP_SEQUENCE=3`）。不要用 `FIXED_STAND`/`FIXED_LAYDOWN` 替代。
   - 复杂姿态与声光动作使用 RCP：`/rcp/execute_task`（action，`ExecuteTaskGoal`）或兼容入口 `/rcp/function_input`（service，仅返回受理）。**直接服务控制与 RCP 不得无序并发抢占同一资源**（LEGS/HEAD/SCREEN/LIGHT/AUDIO_OUT）。
   - service 响应成功、Goal 被受理都**不等于物理动作完成**：必须按 `req_id` 匹配终态报告并现场确认。

4. **安全代码生成规范**：
   - **离线安全优先**：参照 `vbot-lab/recipes/common.py` 骨架——未传 `--execute` 仅打印 JSON 运行计划；运动类还须 `--confirm-motion`；音视频采集须 `--consent`。
   - **有界控制**：接收队列固定深度 16、溢出显式报错；等待超时强制 `(0, 120]` 秒；`KeyboardInterrupt` 有明确停止路径。速度控制循环需连续投递并遵守 bridge 输入中断保护，退出前发送零速度并确认状态。
   - **物理急停至上**：任何软件急停不能替代物理急停开关；运动测试必须在开阔安全场地且有人监护。
   - **执行位置**：Bazel 构建/测试、Recipe 预览、打包在配套开发容器内执行；设备程序以 `vbot` 账户在设备 shell 运行；纯仓库检查可在宿主机。构建成功不代表实机成功。

5. **资源与算力准则**：
   - 运行高负载感知推理（YOLO、MediaPipe、VLM 等）时，建议用 `taskset` 等 CPU 亲和性手段为底盘运控与通信预留核心（工程实践建议，非官方接口契约），避免 CPU 占满导致运控断流。
   - 只订阅应用需要的数据流；相机流按 `half`/`quarter` 变体降载；队列有界并检查时间戳新鲜度。
   - 人体关键点 `confidence` 是 **logit**，须做数值稳定 sigmoid 转换后再按概率设阈值。

6. **社区与支持**：
   - 开发者社区：[forum.vbot.cn](https://forum.vbot.cn/)（帮助反馈 / 技能开发与 AI Agent / 灵感与建议板块）。
   - 技术支持邮箱：`vbot-edu@vbot.cn`（附设备 SN，勿在公开渠道发布 SN）；安全漏洞按 `vbot-lab/SECURITY.zh-CN.md` 私下反馈。
   - 未经明确请求不自动发帖、不上传日志；漏洞细节不进入公开渠道。
