# Profiles 默认配置模板

本目录提供适用于 **Surge iOS / iPadOS** 与 **Surge macOS** 的独立默认配置模板，内置常用策略组、图标与日常分流规则（规则均引用本仓库 GitHub Raw 链接，自动每日更新）。

## 配置文件一览

| 平台 | 文件 | 直接导入 / Raw 链接 |
| --- | --- | --- |
| **Surge iOS / iPadOS** | [`Surge-iOS.conf`](./Surge-iOS.conf) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/profiles/Surge-iOS.conf` |
| **Surge macOS** | [`Surge-macOS.conf`](./Surge-macOS.conf) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/profiles/Surge-macOS.conf` |

---

## 使用方式

1. **导入配置**
   - **iOS**：打开 Surge → 配置 → 从 URL 下载配置，粘贴 `Surge-iOS.conf` 的 Raw 链接（或复制文件内容新建本地配置）。
   - **macOS**：打开 Surge → 配置文件 → 从 URL 下载或新建本地配置，粘贴 `Surge-macOS.conf` 内容。
2. **填入节点订阅或手动节点**
   - 在 `[Proxy Group]` 中找到 **`订阅源`** 一行，将占位地址替换为你的 Surge 订阅链接：
     ```ini
     订阅源 = select, policy-path=你的Surge订阅链接, policy-regex-filter=^(?!.*(剩余|到期|流量|官网|套餐|Traffic|Expire|Reset)), update-interval=86400, hidden=1, no-alert=1, include-all-proxies=1
     ```
   - 若使用手动自建节点，直接在 `[Proxy]` 中填写节点并删除 `订阅源` 中的 `policy-path=...` 即可，`include-all-proxies=1` 会自动将手动节点纳入各分组。

---

## 配置说明

### 1. 双端配置差异

| 配置项 | `Surge-iOS.conf` | `Surge-macOS.conf` |
| --- | --- | --- |
| 本地代理监听 | 关闭局域网访问（`allow-wifi-access = false`） | 仅本机监听 `127.0.0.1:6152` (HTTP) / `6153` (SOCKS5) |
| 系统 Hosts | — | 启用 `read-etc-hosts = true`（适配开发环境） |
| 网络兼容性 | 包含国内银行 / Captive Portal `skip-proxy`、`hide-vpn-icon = true`、`[SSID Setting]` 关闭 Wi-Fi 蜂窝回退，并附带可选蜂窝直连注释项 | 仅跳过本机与私网段 |
| 桌面端进程兜底 | — | 附带常见桌面 App 辅助进程规则（`Claude.app`、`ChatGPT.app`、`Telegram.app`） |

### 2. 策略组结构

策略组图标引用本仓库 [`icons/`](../icons/icons.json) 中的 512×512 官方图标：

- **默认总出口**：`Proxy`（未命中具体分流且非中国大陆流量时的默认出口）
- **日常服务**：
  - `AI`（ChatGPT / Claude / Gemini / Grok 等，优先美/日/新/台/英地区）
  - `Abroad`（GitHub / X / Discord / Reddit / Twitch / Cloudflare 及通用海外服务）
  - `Google`、`Telegram`、`Meta`
  - `Apple`、`Microsoft`（默认优先 `DIRECT` 直连，按需可切换代理）
- **流媒体影音**：`YouTube`、`Netflix`、`Bilibili`（默认 `DIRECT`，港澳台番剧可切换港/台节点）
- **节点管理**：
  - `⚡ 自动测速`：全节点延迟自动择优
  - `全部节点`：手动选择订阅中的所有节点（自动过滤剩余流量/到期提示行）
  - 隐藏地区分组：🇭🇰 香港、🇯🇵 日本、🇸🇬 新加坡、🇺🇸 美国、🇨🇳 台湾、🇬🇧 英国（采用通用中英文与国旗正则）

> 地区分组默认采用兼容性较好的 `url-test`；如使用支持 **Smart 策略组** 的 Surge 版本，可将各地区分组的 `url-test` 改为 `smart`；如需按节点顺序容灾，可改为 `fallback`。

### 3. 分流规则概览

- **广告预匹配拦截**：`rules/REJECT.list`（`pre-matching`）
- **`DOMAIN-SET` 规则**：`Youtube.list`、`Microsoft.list`、`Google.list`、`Amazon.list`，以及中国大陆直连域名（上游 `Loyalsoldier/surge-rules` 每日更新）
- **`RULE-SET` 规则**：`AI`、`Apple`、`Netflix`、`Bilibili`、`Twitch`、`Telegram`、`Discord`、`X`、`Meta`、`Reddit`、`Github`、`Cloudflare`、`Abroad`
- **裸 IP / ASN 兜底**：`rules/ip/` 下对应的 8 份兜底规则（`no-resolve`，置于域名规则之后，避免过早触发 DNS 解析）
- **兜底顺序**：`RULE-SET,LAN,DIRECT` → `GEOIP,CN,DIRECT` → `FINAL,Proxy,dns-failed`

> 如需扩展其他专项分流规则，可按需在本仓库 [`rules/`](../rules/README.md) 目录中选取添加。

### 4. 基础网络参数
- DNS 采用国内双 DoH（阿里 DNS + DNSPod），并设置 `encrypted-dns-follow-outbound-mode = false`，避免全局代理时国内 DNS 绕道海外。
- 启用 `udp-policy-not-supported-behaviour = REJECT`，防止节点不支持 UDP 时意外直连泄漏。
- 搭配默认关闭的 `[MITM]` 占位区块，按需开启后再自行生成或导入证书即可。
