# Surge Ruleset, Profiles & Utilities

[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](./LICENSE)

面向 **Surge（iOS / macOS / tvOS）** 的分流规则集、开箱默认配置模板、策略组 App 图标库与 iOS 面板诊断模块合集。

所有规则基于日常抓包持续维护，按 `DOMAIN-SET`、`RULE-SET` 与 `rules/ip/` 清晰分层；可整套导入快速落地，也可按需单独引入任意规则、图标或诊断模块。

> [!TIP]
> 如需在 Windows / Linux 或 **Clash Party（Mihomo 内核）** 上使用同源分流方案，配套衍生仓库见 **[AMEKIN/Mihomo](https://github.com/AMEKIN/Mihomo)**（每日由 GitHub Actions 自动转换为 Mihomo 原生格式并同步）。

---

## 按需选用

| 使用场景 | 入口 | 内容概览 |
| :--- | :--- | :--- |
| **整套配置开箱使用** | [`profiles/`](./profiles/README.md) | iOS / macOS 独立默认配置模板，填入节点订阅即可运行 |
| **按需引入分流规则** | [`rules/`](./rules/README.md) | 规范化分流规则（覆盖主力服务、小众手游与历史留档） |
| **策略组 App 图标库** | [`icons/icons.json`](./icons/icons.json) | 统一 `512×512` PNG 策略组 App 图标，支持一键订阅 |
| **网络与解锁排查面板** | [`modules/`](./modules/README.md) | Surge iOS 面板诊断与监控 `.sgmodule` 模块 |

---

## 一、快速上手：默认配置模板（`profiles/`）

适合希望快速搭建整套日常分流的用户，内置常用策略组、图标与 GitHub Raw 自动更新规则。导入后仅需在 `[Proxy Group]` 的 `订阅源` 中替换为自己的节点订阅地址即可使用，详见 [`profiles/README.md`](./profiles/README.md)。

| 平台 | 配置文件 | 直接导入 Raw 链接 |
| :--- | :--- | :--- |
| **Surge iOS / iPadOS** | [`Surge-iOS.conf`](./profiles/Surge-iOS.conf) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/profiles/Surge-iOS.conf` |
| **Surge macOS** | [`Surge-macOS.conf`](./profiles/Surge-macOS.conf) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/profiles/Surge-macOS.conf` |

---

## 二、分流规则集（`rules/`）

规则采用统一排版与排序规范（见 [`rules/AGENTS.md`](./rules/AGENTS.md)），按性能与匹配特征拆分为三层，完整目录与一键引用示例见 **[`rules/README.md`](./rules/README.md)**：

- **`DOMAIN-SET`**：`Amazon`、`Google`、`Microsoft`、`Youtube`（及留档 `ChinaDomainSet`），纯域名/后缀结构，匹配开销更低。
- **`RULE-SET`**：涵盖 AI、流媒体、社交社区、游戏平台、金融运营商、小众日服手游专项及历史留档规则。
- **`rules/ip/`**：从主力服务中拆分的裸 IP / ASN 兜底规则，统一后置于域名规则之后并附带 `no-resolve`，避免提前触发本地 DNS 解析。

```ini
# 最小引用示例（可直接粘贴至 [Rule] 对应段位）
DOMAIN-SET,https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Google.list,Google,extended-matching
RULE-SET,https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/AI.list,AI,extended-matching,no-resolve
RULE-SET,https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ip/Telegram.list,Telegram,no-resolve
```

### 小众与日服手游专项规则（`RULE-SET`）

面向常规上游规则库较少覆盖的日服与小众手游，按实际抓包整理留档：

| 游戏名称 | 规则文件 | Raw 订阅链接 |
| :--- | :--- | :--- |
| ネコぱら セカイコネクト | [`NekoparaSekaiConnect.list`](./rules/NekoparaSekaiConnect.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/NekoparaSekaiConnect.list` |
| ステラソラ | [`StellaSoraJP.list`](./rules/StellaSoraJP.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/StellaSoraJP.list` |
| ドラゴンクエストスマッシュグロウ | [`DoragonKuesuto.list`](./rules/DoragonKuesuto.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/DoragonKuesuto.list` |
| レリオン：NPCたちの生存記 | [`RELLION-NPC-Survival.list`](./rules/RELLION-NPC-Survival.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/RELLION-NPC-Survival.list` |
| Dragon Village 3 | [`DragonVillage3.list`](./rules/DragonVillage3.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/DragonVillage3.list` |
| メメントモリ（MementoMori） | [`MementoMori.list`](./rules/MementoMori.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/MementoMori.list` |
| ドットアビス | [`Dottoabisu.list`](./rules/Dottoabisu.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Dottoabisu.list` |
| 無職転生【クロエコ】 | [`Kuroeko.list`](./rules/Kuroeko.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Kuroeko.list` |

---

## 三、策略组 App 图标库（`icons/`）

收录常见服务与 App 对应的策略组图标，全部统一为 `512×512` PNG，适用于 Surge 策略组图标美化（可直接订阅合集，也可按文件名引用单张 PNG）。

- **Surge 图标合集订阅链接**（Surge → 设置 / 策略组图标 → 添加图标合集 URL）：
  ```text
  https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/icons/icons.json
  ```

<details>
<summary>查看已收录的图标分类概览</summary>

- **AI 服务**：`ChatGPT`、`Claude`、`GoogleGemini`、`Grok`、`MetaAI`
- **流媒体与影音**：`Netflix`、`Disney`、`YouTube`、`Hulu`、`Paramount`、`TikTok`、`AppleTV`、`bilibili`、`bilibiliB`、`bilibiliW`、`Shazam`
- **社交与社区**：`TelegramMessenger`、`Discord`、`X`、`Facebook`、`Instagram`、`MetaMessenger`、`MetaHorizon`、`Reddit`、`NAVER`
- **系统、开发与代理工具**：`AppleCare`、`AppleClassicMac`、`Google`、`GoogleChrome`、`Windows`、`Surge5`、`Shadowrocket`、`Tailscale`、`Termius`、`FlowerCloud`、`UnityRemote5`
- **游戏与日区内容**：`SteamMobile`、`EpicGames`、`DMM`
- **金融、运营商与生活**：`Bybit`、`OKX`、`Krak`、`PayPal`、`eBay`、`giffgaff`、`7Eleven`、`BURGERKING`、`DominosPizzaUSA`、`KFC`、`McDonald`

完整图标文件列表见 [`icons/`](./icons/) 与 [`icons/icons.json`](./icons/icons.json)。

</details>

---

## 四、面板诊断与监控模块（`modules/`）

用于日常 DNS 诊断、出口质量检查、节点测速、流媒体解锁测试与异常请求排查（均面向 Surge iOS 面板）。安装方式与可配参数说明见 **[`modules/README.md`](./modules/README.md)**。

| 模块 | 核心用途 | 参数要求 | 模块文件 |
| :--- | :--- | :--- | :--- |
| **DNS 诊断与缓存维护** | 测试 AliDNS / DNSPod DoH 延迟，点击一键清缓存 | 开箱即用 | [`DNS-Status-Cache-Maintenance.sgmodule`](./modules/DNS-Status-Cache-Maintenance.sgmodule) |
| **网络出口质量检测** | 展示直连 IP、代理出口 IP、地区与延迟 | 开箱即用 | [`proxy-ip.sgmodule`](./modules/proxy-ip.sgmodule) |
| **Proxy 节点测速** | 对指定策略组出口进行 10 秒 Cloudflare 延迟与上下行测速 | 可选 `PROXY_GROUP` | [`Proxy-SpeedTest.sgmodule`](./modules/Proxy-SpeedTest.sgmodule) |
| **流媒体解锁检测** | 检测当前出口对 Netflix / Disney+ / YouTube / Prime Video 解锁状态 | 支持自定义策略组 | [`Stream-Group-Unlock.sgmodule`](./modules/Stream-Group-Unlock.sgmodule) |
| **FINAL 命中监控** | 扫描最近命中 `FINAL` 的请求，辅助发现遗漏规则 | 开箱即用 | [`FINAL-Leak-Monitor.sgmodule`](./modules/FINAL-Leak-Monitor.sgmodule) |
| **请求失败监控** | 扫描最近请求中的超时、DNS 失败与 HTTP 5xx | 开箱即用 | [`Request-Failure-Monitor.sgmodule`](./modules/Request-Failure-Monitor.sgmodule) |
| **DeepSeek 余额监控** | 面板展示余额并支持低余额定时通知 | **需填 `API_KEY`** | [`DeepSeek-Balance.sgmodule`](./modules/DeepSeek-Balance.sgmodule) |

<details>
<summary>展开复制全部模块的 Raw 安装链接</summary>

```text
# DNS 诊断与缓存维护
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/DNS-Status-Cache-Maintenance.sgmodule

# 网络出口质量检测
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/proxy-ip.sgmodule

# Proxy 节点测速
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/Proxy-SpeedTest.sgmodule

# 流媒体解锁检测
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/Stream-Group-Unlock.sgmodule

# FINAL 命中监控
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/FINAL-Leak-Monitor.sgmodule

# 请求失败监控
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/Request-Failure-Monitor.sgmodule

# DeepSeek 余额监控（安装后需在模块参数中填入 API_KEY）
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/DeepSeek-Balance.sgmodule
```

</details>

---

## 仓库结构

| 目录 | 说明 |
| :--- | :--- |
| [`profiles/`](./profiles/README.md) | Surge iOS / macOS 独立默认配置模板 |
| [`rules/`](./rules/README.md) | 分流规则集（`DOMAIN-SET` / `RULE-SET` / `rules/ip/`）与排版规范 [`AGENTS.md`](./rules/AGENTS.md) |
| [`icons/`](./icons/) | 统一 `512×512` 策略组 App 图标及 [`icons.json`](./icons/icons.json) 订阅清单 |
| [`modules/`](./modules/README.md) | Surge iOS 面板诊断与监控模块 |
| [`scripts/`](./scripts/) | 面板模块配套的 `.js` 脚本 |
| [`tools/`](./tools/) | 规则转换辅助脚本（`convert_china_domainset.py`） |
| [`LICENSE`](./LICENSE) | 许可协议全文（`MITNC-1.1`，`LicenseRef-MITNC-1.1`） |

---

## 许可协议与版权声明

本仓库的原创内容（包括 `profiles/` 配置模板、`modules/` 诊断模块、`scripts/` 与 `tools/` 脚本、文档，以及由本人维护整理的分流规则汇编）采用 **[MIT + No Capture License (`MITNC-1.1`)](./LICENSE)**（`SPDX-License-Identifier: LicenseRef-MITNC-1.1`，源码可用协议，非 OSI 开源）。

- **`NC` 表示 No Capture（反俘获），并非 NonCommercial**：对未被排除的所有个人、研究者与企业，商业使用、修改、分发与再许可均 100% 免费允许；同时依据欧盟指令 2019/790 第 4(3) 条及全球等效法律明确保留文本与数据挖掘（TDM）权利。
- **第三方 App 图标例外（`icons/`）**：`icons/*.png` 所收录的第三方应用图标与商标版权归各自原厂权利人所有，仅作个人代理策略组视觉标识用途，**不适用本仓库的 `MITNC-1.1` 许可协议**。如涉及权利异议，请联系移除。
- **上游参考数据归属**：部分规则条目参考了 [`v2fly/domain-list-community`](https://github.com/v2fly/domain-list-community)（MIT License）及 Cloudflare / Telegram 官方公开 CIDR，相关上游来源的原始版权与许可条款保持不变。
