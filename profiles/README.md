# Profiles 默认配置模板

本目录提供适用于 **Surge iOS / iPadOS** 与 **Surge macOS** 的独立默认配置模板。两份配置均零硬编码节点，内置日常策略组、[`icons/`](../icons/icons.json) 策略组图标与本仓库 GitHub Raw 分流规则（自动每日更新）。

| 平台 | 配置文件 | 直接导入 Raw 链接 |
| :--- | :--- | :--- |
| **Surge iOS / iPadOS** | [`Surge-iOS.conf`](./Surge-iOS.conf) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/profiles/Surge-iOS.conf` |
| **Surge macOS** | [`Surge-macOS.conf`](./Surge-macOS.conf) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/profiles/Surge-macOS.conf` |

---

## 快速启用（2 步）

1. **导入模板**
   - **iOS**：打开 Surge → 配置 → 从 URL 下载配置，填入 `Surge-iOS.conf` 的 Raw 链接（或新建本地配置粘贴内容）。
   - **macOS**：打开 Surge → 配置文件 → 从 URL 下载或新建本地配置，填入 `Surge-macOS.conf`。
2. **替换为自己的节点订阅或手动节点**

> [!IMPORTANT]
> 导入后唯一必填改动：在 `[Proxy Group]` 中找到 **`订阅源`** 一行，将 `policy-path=` 后的占位地址替换为你的 Surge 订阅链接：
> ```ini
> 订阅源 = select, policy-path=你的Surge订阅链接, policy-regex-filter=^(?!.*(剩余|到期|流量|官网|套餐|Traffic|Expire|Reset)), update-interval=86400, hidden=1, no-alert=1, include-all-proxies=1
> ```
> 若使用手动自建节点，直接在 `[Proxy]` 中填写节点并删去 `订阅源` 行的 `policy-path=...` 即可，`include-all-proxies=1` 会自动纳入全部手动节点。

---

## 配置设计概览

### 1. 双端差异

| 配置项 | `Surge-iOS.conf` | `Surge-macOS.conf` |
| :--- | :--- | :--- |
| **本地监听** | 关闭局域网代理（`allow-wifi-access = false`） | 仅本机监听 `127.0.0.1:6152`（HTTP）/ `6153`（SOCKS5） |
| **系统 Hosts** | — | 启用 `read-etc-hosts = true`（兼容本地开发） |
| **网络兼容细节** | 内置国内银行 / Captive Portal `skip-proxy`、`hide-vpn-icon = true`、`[SSID Setting]` 关闭蜂窝回退，并附带可选蜂窝直连注释项 | 仅跳过本机与私有网段 |
| **桌面进程兜底** | — | 附带常见桌面端辅助进程规则（`Claude.app`、`ChatGPT.app`、`Telegram.app`） |

### 2. 策略组结构

- **默认总出口**：`Proxy`（未命中具体分流且非中国大陆流量时的默认出口）
- **日常服务**：
  - `AI`（ChatGPT / Claude / Gemini / Grok 等，优先美/日/新/台/英地区）
  - `Abroad`（GitHub / X / Discord / Reddit / Twitch / Cloudflare 及通用海外服务）
  - `Google`、`Telegram`、`Meta`
  - `Apple`、`Microsoft`（默认 `DIRECT` 直连，按需可切代理）
- **流媒体影音**：`YouTube`、`Netflix`、`Bilibili`（默认 `DIRECT`，港澳台番剧可切换港/台节点）
- **节点与地区分组**：
  - `⚡ 自动测速`（全节点延迟择优）、`全部节点`（自动过滤流量/到期提示行）
  - 隐藏地区分组：🇭🇰 香港、🇯🇵 日本、🇸🇬 新加坡、🇺🇸 美国、🇨🇳 台湾、🇬🇧 英国（兼容常见中英文与国旗命名）

### 3. 分流顺序与网络参数

1. **广告预拦截**：`rules/REJECT.list`（`pre-matching`）
2. **高频服务域名**：`RULE-SET`（`AI`、`Apple`、`Netflix`、`Bilibili`、`Twitch`、`Telegram`、`Discord`、`X`、`Meta`、`Reddit`、`Github`、`Cloudflare`、`Abroad`）+ `DOMAIN-SET`（`Youtube`、`Microsoft`、`Google`、`Amazon`）
3. **中国大陆直连**：上游 `Loyalsoldier/surge-rules` 每日更新 `direct.txt`
4. **裸 IP / ASN 兜底**：`rules/ip/` 下对应核心服务的兜底规则（`Apple`、`Telegram`、`Netflix`、`Bilibili`、`Twitch`、`X`、`Meta`、`Cloudflare`，均带 `no-resolve`）
5. **最终兜底**：`RULE-SET,LAN,DIRECT` → `GEOIP,CN,DIRECT` → `FINAL,Proxy,dns-failed`

基础参数采用国内双 DoH（阿里 DNS + DNSPod）并关闭 `encrypted-dns-follow-outbound-mode` 防止全局模式下国内 DNS 绕远；开启 `udp-policy-not-supported-behaviour = REJECT` 避免 UDP 泄漏；`[MITM]` 保留占位并默认关闭。

---

## 常见微调

<details>
<summary>切换地区分组测速模式（Smart / Fallback）</summary>

地区分组默认使用兼容性最高的 `url-test`。如你的 Surge 版本支持 **Smart 策略组**，可将各地区分组类型替换为 `smart`；若更倾向按节点顺序主备容灾，可改为 `fallback`。

</details>

<details>
<summary>按需追加本仓库其他专项规则或手游规则</summary>

如需新增游戏平台（如 `Steam`、`Epic`、`Hoyoverse`）、金融交易所或日服手游分流，可在 [`rules/README.md`](../rules/README.md) 中选取对应链接，插入 `[Rule]` 中「中国大陆直连」之前的对应位置即可；若规则带有配套 `rules/ip/<Service>.list`，同步追加至底部裸 IP 兜底段。

</details>
