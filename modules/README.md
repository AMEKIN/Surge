# Modules 面板与监控模块

所有模块均可通过 Raw 链接直接安装到 Surge：

| # | 模块名称 | 文件名 | 说明 |
| --- | --- | --- | --- |
| 1 | DNS 诊断与缓存维护 | `DNS-Status-Cache-Maintenance.sgmodule` | 测试 AliDNS 与 DNSPod 真实 DoH 延迟，点击可清理 Surge DNS 缓存 |
| 2 | FINAL 命中监控 | `FINAL-Leak-Monitor.sgmodule` | 读取最近请求中的 `FINAL` 命中，定位可能遗漏的分流规则 |
| 3 | Proxy 节点测速 | `Proxy-SpeedTest.sgmodule` | 测试指定策略组当前出口的 Cloudflare 延迟、下载与上传速度 |
| 4 | 流媒体解锁检测 | `Stream-Group-Unlock.sgmodule` | 检测指定策略组当前节点的 Netflix、Disney+、YouTube、Prime Video 解锁状态 |
| 5 | 网络出口质量检测 | `proxy-ip.sgmodule` | 显示本地直连 IP、代理出口 IP、地理位置与网络延迟 |
| 6 | 请求失败监控 | `Request-Failure-Monitor.sgmodule` | 扫描最近请求中的网络失败、超时、DNS 失败与 HTTP 5xx |
| 7 | DeepSeek 余额显示 | `DeepSeek-Balance.sgmodule` | 面板显示 DeepSeek API 余额，支持定时检查与低余额通知 |
