# Surge 自用规则、图标与模块合集

自用的 Surge 分流规则、512×512 官方 App 图标库、面板模块及配套脚本合集。  
规则来源于实际抓包请求与整理整合，主要面向日常主力分流与小众自玩手游分流；面板模块用于日常 DNS、出口质量、节点测速、流媒体解锁与异常请求排查。

## 目录结构

| 目录 | 说明 |
| --- | --- |
| [`profiles/`](./profiles/README.md) | Surge iOS / macOS 默认配置模板（独立配置、内置日常策略组与分流规则） |
| [`rules/`](./rules/README.md) | 常用服务分流规则（`RULE-SET` / `DOMAIN-SET`）、`rules/ip/` 裸 IP/ASN 兜底规则、以及自玩手游规则 |
| [`icons/`](./icons/icons.json) | 50 个 App 官方图标（统一 512×512 PNG）及 Surge 图标合集订阅清单 `icons.json` |
| [`modules/`](./modules/README.md) | 7 个 Surge 面板与监控 `.sgmodule` 模块 |
| [`scripts/`](./scripts/) | 面板模块对应的 8 个 `.js` 脚本 |
| [`tools/`](./tools/) | 规则转换辅助脚本（`convert_china_domainset.py`） |

---

## 一、规则合集（`rules/`）

完整规则列表与格式说明（哪些需用 `DOMAIN-SET`、哪些需用 `RULE-SET`）请查看 [`rules/README.md`](./rules/README.md)；规则统一排版与维护规范见 [`rules/AGENTS.md`](./rules/AGENTS.md)。

> **使用提示**：`Amazon.list`、`Google.list`、`Microsoft.list`、`Youtube.list`（以及保留的 `ChinaDomainSet.list`）为 **`DOMAIN-SET`** 格式；其余 `.list` 文件均为 **`RULE-SET`** 格式。部分服务的裸 IP / ASN 规则已拆至 `rules/ip/` 目录，建议放在域名规则之后并配合 `no-resolve` 使用。

### 自玩手游专项规则（`RULE-SET`）

| 游戏名称 | 订阅链接 |
| --- | --- |
| ネコぱら セカイコネクト（NekoparaSekaiConnect） | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/NekoparaSekaiConnect.list` |
| ステラソラ（StellaSoraJP） | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/StellaSoraJP.list` |
| ドラゴンクエストスマッシュグロウ（DoragonKuesuto） | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/DoragonKuesuto.list` |
| レリオン：NPCたちの生存記（RELLION-NPC-Survival） | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/RELLION-NPC-Survival.list` |
| Dragon Village 3 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/DragonVillage3.list` |
| メメントモリ（MementoMori: AFKRPG） | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/MementoMori.list` |
| ドットアビス（Dottoabisu） | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Dottoabisu.list` |
| 無職転生 〜異世界行ったら本気だす〜 【クロエコ】（Kuroeko） | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Kuroeko.list` |

---

## 二、图标合集（`icons/`）

图标均来源于对应 App 官方 Icon，尺寸统一为 `512×512`（PNG），目前在 Surge 中测试正常，其他代理客户端未逐一验证。

- **图标合集订阅链接**：  
  `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/icons/icons.json`

---

## 三、面板与监控模块（`modules/`）

更多说明见 [`modules/README.md`](./modules/README.md)。

| 模块 | 说明 | 订阅链接 |
| --- | --- | --- |
| DNS 诊断与缓存维护 | 测试 AliDNS / DNSPod DoH 延迟并支持一键清理 DNS 缓存 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/DNS-Status-Cache-Maintenance.sgmodule` |
| FINAL 命中监控 | 查看最近命中 `FINAL` 的请求，辅助排查遗漏规则 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/FINAL-Leak-Monitor.sgmodule` |
| Proxy 节点测速 | 测试指定策略组当前出口的延迟与上传/下载速度 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/Proxy-SpeedTest.sgmodule` |
| 流媒体解锁检测 | 检测指定策略组当前节点的 Netflix / Disney+ / YouTube / Prime Video 解锁情况 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/Stream-Group-Unlock.sgmodule` |
| 网络出口质量检测 | 显示本地直连 IP、代理出口 IP、地理位置与延迟 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/proxy-ip.sgmodule` |
| 请求失败监控 | 扫描最近请求中的网络失败、超时、DNS 失败与 HTTP 5xx | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/Request-Failure-Monitor.sgmodule` |
| DeepSeek 余额显示 | 面板显示 DeepSeek API 余额，支持定时低余额提醒 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/modules/DeepSeek-Balance.sgmodule` |

---

## 四、默认配置模板（`profiles/`）

提供适用于 Surge iOS / macOS 的独立默认配置模板，内置常用策略组与本仓库 GitHub Raw 日常分流规则，导入后在 `[Proxy Group]` 的 `订阅源` 中填入订阅链接即可使用。详细说明见 [`profiles/README.md`](./profiles/README.md)。

| 平台 | 配置文件 | 直接导入 / Raw 链接 |
| --- | --- | --- |
| Surge iOS / iPadOS | [`profiles/Surge-iOS.conf`](./profiles/Surge-iOS.conf) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/profiles/Surge-iOS.conf` |
| Surge macOS | [`profiles/Surge-macOS.conf`](./profiles/Surge-macOS.conf) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/profiles/Surge-macOS.conf` |
