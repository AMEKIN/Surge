# Modules 面板诊断与监控模块

本目录收录用于日常网络排查、出口检测与状态监控的 Surge `.sgmodule` 模块，对应脚本位于 [`scripts/`](../scripts/)。

> [!NOTE]
> **适用平台与安装方式**：以下模块均标注 `#!system=ios`，面向 **Surge iOS / iPadOS** 首页信息面板。  
> 在 Surge iOS 中进入 **模块 → 从 URL 安装新模块**，粘贴对应 Raw 链接即可启用。

---

## 模块一览

| 模块名称 | 说明 | 参数要求 | 模块源码 / Raw 安装链接 |
| :--- | :--- | :--- | :--- |
| **DNS 诊断与缓存维护** | 测试 AliDNS / DNSPod 真实 DoH 延迟，点击面板一键清理 DNS 缓存 | 无需配置 | [`DNS-Status-Cache-Maintenance.sgmodule`](./DNS-Status-Cache-Maintenance.sgmodule)<br>`https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/DNS-Status-Cache-Maintenance.sgmodule` |
| **网络出口质量检测** | 显示本地直连 IP、代理出口 IP、地理位置与延迟 | 无需配置 | [`proxy-ip.sgmodule`](./proxy-ip.sgmodule)<br>`https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/proxy-ip.sgmodule` |
| **Proxy 节点测速** | 固定 10 秒测试指定策略组出口的 Cloudflare 延迟与上下行速度 | 可选 `PROXY_GROUP` | [`Proxy-SpeedTest.sgmodule`](./Proxy-SpeedTest.sgmodule)<br>`https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/Proxy-SpeedTest.sgmodule` |
| **流媒体解锁检测** | 检测指定策略组当前节点的 Netflix / Disney+ / YouTube / Prime Video 解锁状态（不切换节点） | 支持自定义策略组 | [`Stream-Group-Unlock.sgmodule`](./Stream-Group-Unlock.sgmodule)<br>`https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/Stream-Group-Unlock.sgmodule` |
| **FINAL 命中监控** | 扫描最近请求中的 `FINAL` 命中，辅助排查可能遗漏的分流规则 | 无需配置 | [`FINAL-Leak-Monitor.sgmodule`](./FINAL-Leak-Monitor.sgmodule)<br>`https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/FINAL-Leak-Monitor.sgmodule` |
| **请求失败监控** | 扫描最近请求中的网络失败、超时、DNS 失败与 HTTP 5xx（默认排除 `REJECT` 与 HTTP 4xx） | 无需配置 | [`Request-Failure-Monitor.sgmodule`](./Request-Failure-Monitor.sgmodule)<br>`https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/Request-Failure-Monitor.sgmodule` |
| **DeepSeek 余额监控** | 面板展示 DeepSeek API 余额，每 30 分钟后台检查并在低于阈值时通知 | **必填 `API_KEY`** | [`DeepSeek-Balance.sgmodule`](./DeepSeek-Balance.sgmodule)<br>`https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/DeepSeek-Balance.sgmodule` |

---

## 可配置模块参数说明

安装带参数的模块后，可在 Surge 模块详情页的「参数」栏直接修改默认值：

### 1. `DeepSeek-Balance.sgmodule`（需配置）

| 参数 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `API_KEY` | `replace_with_your_key` | **必填**，填入 DeepSeek 官方 API Key |
| `PROXY_GROUP` | `Proxy` | 直连查询失败时使用的备用代理策略组 |
| `LOW_BALANCE` | `5` | 触发低余额通知的阈值 |
| `REMIND_HOURS` | `12` | 持续低余额时重复提醒的间隔小时数 |

### 2. `Stream-Group-Unlock.sgmodule`（可选）

| 参数 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `NETFLIX_GROUP` / `DISNEY_GROUP` / `YOUTUBE_GROUP` / `PRIME_GROUP` | `auto` | 各流媒体对应的策略组名，默认 `auto` 自动匹配 |
| `UPDATE_INTERVAL` | `86400` | 面板自动刷新间隔（秒） |
| `NOTIFY` | `0` | 解锁结果变化时是否发送通知（`1` 开启，`0` 关闭） |
| `ICON` / `COLOR` | `play.tv.fill` / `#FF2D55` | 面板显示图标与颜色 |

### 3. `Proxy-SpeedTest.sgmodule`（可选）

| 参数 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `PROXY_GROUP` | `Proxy` | 测速目标策略组名称 |
