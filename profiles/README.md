# Profiles 默认配置模板（iOS & macOS 开箱即用）

本目录提供两份面向日常使用的 **Surge 默认独立配置**，基于实际日常调优参数整理，已彻底移除个人隐私、密钥、私有节点、证书及游戏类分流规则，所有分流规则直接引用本仓库 GitHub Raw 链接，新人复制或下载导入后**只需填入自己的订阅链接即可直接使用**。

## 配置文件一览

| 平台 | 文件 | 直接导入 / Raw 链接 |
| --- | --- | --- |
| **Surge iOS / iPadOS** | [`Surge-iOS.conf`](./Surge-iOS.conf) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/profiles/Surge-iOS.conf` |
| **Surge macOS** | [`Surge-macOS.conf`](./Surge-macOS.conf) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/profiles/Surge-macOS.conf` |

---

## 新人 2 步快速上手

1. **导入配置**
   - **iOS**：打开 Surge → 配置 → 从 URL 下载配置，粘贴 `Surge-iOS.conf` 的 Raw 链接（或复制文件内容新建本地配置）。
   - **macOS**：打开 Surge → 配置文件 → 从 URL 下载或新建本地配置，粘贴 `Surge-macOS.conf` 内容。
2. **填写你的节点订阅链接**
   - 在配置中的 `[Proxy Group]` 找到 **`订阅源`** 这一行，将占位地址替换为你的 Surge 订阅链接：
     ```ini
     订阅源 = select, policy-path=你的Surge订阅链接, policy-regex-filter=^(?!.*(剩余|到期|流量|官网|套餐|Traffic|Expire|Reset)), update-interval=86400, hidden=1, no-alert=1, include-all-proxies=1
     ```
   - 如果你不使用订阅链接，而是手动填写自建节点，直接把节点写在 `[Proxy]` 中并删掉 `订阅源` 里的 `policy-path=...` 参数即可，`include-all-proxies=1` 会自动把你的手动节点纳入全部分组。

---

## 配置设计说明

### 1. iOS 与 macOS 两份配置的差异

| 配置项 | `Surge-iOS.conf` | `Surge-macOS.conf` |
| --- | --- | --- |
| 本地代理监听端口 | 不开放（`allow-wifi-access = false`） | 仅本机监听 `127.0.0.1:6152` (HTTP) / `6153` (SOCKS5) |
| 系统 Hosts 读取 | — | `read-etc-hosts = true`（适配开发环境） |
| 移动网络与兼容性 | 包含国内银行/Captive Portal `skip-proxy`、`hide-vpn-icon = true`、`[SSID Setting]` 关闭 Wi-Fi 蜂窝回退；另附可选注释开关支持蜂窝直连 | 仅跳过本机与私网段 |
| 桌面端进程兜底 | — | 附带常见日常 App 兜底（`Claude.app`、`ChatGPT.app`、`Telegram.app`） |

### 2. 内置策略组结构

所有策略组图标均引用本仓库 [`icons/`](../icons/icons.json) 中的 512×512 官方图标：

- **默认总出口**：`Proxy`（未命中具体分流且非中国大陆流量时的默认代理）
- **日常服务**：
  - `AI`（ChatGPT / Claude / Gemini / Grok 等，默认优先美/日/新/台/英节点，避开受限地区）
  - `Abroad`（GitHub / X / Discord / Reddit / Twitch / Cloudflare 及通用海外服务）
  - `Google`、`Telegram`、`Meta`
  - `Apple`、`Microsoft`（默认优先 `DIRECT` 直连，按需可一键切代理）
- **流媒体影音**：`YouTube`、`Netflix`、`Bilibili`（默认 `DIRECT`，看港澳台番剧可切港/台节点）
- **节点管理**：
  - `⚡ 自动测速`：自动挑选延迟最优节点
  - `全部节点`：手动选择订阅中的任意节点（自动过滤剩余流量/到期提示行）
  - 隐藏地区自动分组：🇭🇰 香港、🇯🇵 日本、🇸🇬 新加坡、🇺🇸 美国、🇨🇳 台湾、🇬🇧 英国（采用通用中英文与国旗正则，适配主流机场命名）

> **进阶提示**：地区分组默认使用兼容性最好的 `url-test`；如果你的 Surge 版本支持 **Smart 策略组**，可将各地区分组的 `url-test` 替换为 `smart`；如果希望按节点顺序故障转移，可替换为 `fallback`。

### 3. 日常分流规则（不含游戏规则）

- **广告预匹配拦截**：`rules/REJECT.list`（`pre-matching`）
- **高效 `DOMAIN-SET` 匹配**：`Youtube.list`、`Microsoft.list`、`Google.list`、`Amazon.list`，以及中国大陆直连域名（上游 `Loyalsoldier/surge-rules` 每日更新）
- **服务 `RULE-SET` 匹配**：`AI`、`Apple`、`Netflix`、`Bilibili`、`Twitch`、`Telegram`、`Discord`、`X`、`Meta`、`Reddit`、`Github`、`Cloudflare`、`Abroad`
- **裸 IP / ASN 兜底**：`rules/ip/` 下对应的 8 份 IP/ASN 兜底规则（均带 `no-resolve`，位于域名规则之后，避免过早触发 DNS 解析）
- **兜底顺序**：`RULE-SET,LAN,DIRECT` → `GEOIP,CN,DIRECT` → `FINAL,Proxy,dns-failed`

> 如后续有游戏、交易所或专项网站需求，可按需从本仓库 [`rules/`](../rules/README.md) 目录中自行补充对应规则与策略组。

### 4. 安全与隐私特性
- 国内双 DoH（阿里 DNS + DNSPod）并设置 `encrypted-dns-follow-outbound-mode = false`，防止全局代理时 DNS 绕道海外。
- 启用 `udp-policy-not-supported-behaviour = REJECT`，防止节点不支持 UDP 时意外直连泄漏。
- 未开启远程控制接口、HTTP API 外部访问或 MITM 证书，确保开箱即用时的默认安全性。
