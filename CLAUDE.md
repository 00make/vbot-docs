# Claude Code Configuration & Agent Directives

> 本文件导入 [AGENTS.md](AGENTS.md)，为 Claude Code 提供任务执行约束。
> 唯一官方事实源：[VitaDynamics/vbot-lab](https://github.com/VitaDynamics/vbot-lab)（开发分支 `release/V1.6.0`）。

@AGENTS.md

## 核心开发指令与规范

1. **查阅事实优先**：
   - 生成代码前，先查 [catalog/capabilities.json](catalog/capabilities.json)（与 `vbot-lab/catalog/capabilities.json` 同步）确认能力与接口，再读 `vbot-lab` 对应接口文档与 Schema。
   - 优先加载 `vbot-lab` 内置 Skills：Claude Code 经 `.claude/skills/`（`vbot-dev-setup` / `vbot-app-dev` / `vbot-diagnose`），Codex 经 `.agents/skills/`，两者同源 `skills/`。
   - 严禁凭空构造 ROS 2 话题名或 Aorta 路由名；字段与类型以 `vbot-lab/schemas/` 为准。

2. **生产级脚本骨架**（参照 `vbot-lab/recipes/common.py`）：
   - 接收队列深度固定 16，溢出显式报错；
   - 等待超时强制有界 `(0, 120]` 秒；
   - 未带 `--execute` 仅打印 JSON 运行计划；运动须 `--confirm-motion`，音视频采集须 `--consent`；
   - 捕获 `KeyboardInterrupt` 有明确停止路径；速度控制退出前发送全零速度并确认状态；
   - service 受理 ≠ 完成：按 `req_id` 匹配终态报告，超时报告“结果未知”，不盲目重发。

3. **双脑网络认知**：
   - 计算板：`192.168.126.2`（SSH 用户 `vbot`，普通用户，未开放 root/sudo）；
   - 网关板：`192.168.127.10`（Agent HTTP API `:8787`；MCP 工具服务默认入口 `192.168.127.2:18080/mcp`）；
   - 本机有线网卡：`192.168.126.100/24`；Wi-Fi 走 Vbot App 配网，IP 在 App「设置 → 关于」查看；
   - 通信主干：Aorta (Zenoh) 为主；ROS 2 Humble 为设备本机 bridge 子集（Domain 178，`ROS_LOCALHOST_ONLY=1`）。

4. **硬件红线**：
   - 电池为内置动力锂电池（固定安装），电量经 `/bms_state` 读取；严禁生成“拆下电池断电/替换整块电池”类操作；
   - 高负载推理用 CPU 亲和性隔离为运控预留核心；软件急停不替代物理急停。
