# Rules 规则集目录

本目录维护 Surge 分流规则集，所有文件均遵循统一排版与排序规范（见 [`AGENTS.md`](./AGENTS.md)），并每日自动同步转换为 Mihomo 原生格式至 [AMEKIN/Mihomo](https://github.com/AMEKIN/Mihomo/tree/main/rules)。

- **统一 Raw 前缀**：`https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/<路径>`

> [!IMPORTANT]
> **引用语法必须与规则类型一致**：
> - **`DOMAIN-SET`**（`Amazon`、`Google`、`Microsoft`、`Youtube`、`ChinaDomainSet`）：仅含纯域名/后缀（如 `.google.com`），**必须**使用 `DOMAIN-SET,<URL>,<策略>` 引用；
> - **`RULE-SET`**（其余所有主规则、手游规则及 `rules/ip/`）：标准规则条目，使用 `RULE-SET,<URL>,<策略>` 引用；
> - **`rules/ip/`**（裸 IP / ASN 兜底）：建议放在全部域名规则之后、国内直连/最终兜底之前，且**必须附带 `no-resolve`**。

---

## 推荐引用模板（`[Rule]`）

```ini
# 1. 广告与无效请求预拦截
RULE-SET,https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/REJECT.list,REJECT,pre-matching,extended-matching,no-resolve

# 2. 常规服务 RULE-SET（按需选取）
RULE-SET,https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/AI.list,AI,extended-matching,no-resolve
RULE-SET,https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Telegram.list,Telegram,extended-matching,no-resolve

# 3. 大型纯域名服务 DOMAIN-SET（高效率匹配）
DOMAIN-SET,https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Google.list,Google,extended-matching
DOMAIN-SET,https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Youtube.list,YouTube,extended-matching

# 4. 裸 IP / ASN 兜底（置于域名规则之后，避免提前触发 DNS 解析）
RULE-SET,https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ip/Telegram.list,Telegram,no-resolve
```

---

## 一、主力规则集

### 1. 高频大型平台（`DOMAIN-SET`）

| 规则文件 | 服务范围 | Raw 订阅链接 |
| :--- | :--- | :--- |
| [`Amazon.list`](./Amazon.list) | Amazon 主站、区域站点与配套服务 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Amazon.list` |
| [`Google.list`](./Google.list) | Google 核心、Workspace、开发者与 Firebase | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Google.list` |
| [`Microsoft.list`](./Microsoft.list) | Microsoft 365、Azure、Xbox 与系统服务 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Microsoft.list` |
| [`Youtube.list`](./Youtube.list) | YouTube 主站、音视频与 CDN 域名 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Youtube.list` |

### 2. 日常服务与平台（`RULE-SET`）

| 分类 | 规则文件 | 配套 `rules/ip/` | 说明 |
| :--- | :--- | :--- | :--- |
| **广告预拦截** | [`REJECT.list`](./REJECT.list) | — | 广告与无效请求预拦截（推荐附带 `pre-matching`） |
| **AI 与开发** | [`AI.list`](./AI.list) | — | ChatGPT、Claude、Gemini、Grok 等主流 AI 服务 |
| | [`Github.list`](./Github.list) | — | GitHub 主站、Raw、Actions、Releases 等 |
| | [`Cloudflare.list`](./Cloudflare.list) | [`ip/Cloudflare.list`](./ip/Cloudflare.list) | Cloudflare 控制台与核心服务 |
| **区域 / 通用** | [`Abroad.list`](./Abroad.list) | — | 通用海外服务补充规则 |
| **苹果与流媒体** | [`Apple.list`](./Apple.list) | [`ip/Apple.list`](./ip/Apple.list) | Apple 生态核心服务 |
| | [`Netflix.list`](./Netflix.list) | [`ip/Netflix.list`](./ip/Netflix.list) | Netflix 主站与流媒体 CDN |
| | [`Bilibili.list`](./Bilibili.list) | [`ip/Bilibili.list`](./ip/Bilibili.list) | 哔哩哔哩主站与港澳台番剧接口 |
| | [`Twitch.list`](./Twitch.list) | [`ip/Twitch.list`](./ip/Twitch.list) | Twitch 直播与推流服务 |
| **社交与社区** | [`Telegram.list`](./Telegram.list) | [`ip/Telegram.list`](./ip/Telegram.list) | Telegram 客户端与 Web 服务 |
| | [`Discord.list`](./Discord.list) | — | Discord 文字、语音与媒体节点 |
| | [`X.list`](./X.list) | [`ip/X.list`](./ip/X.list) | X（Twitter）核心与媒体域 |
| | [`Meta.list`](./Meta.list) | [`ip/Meta.list`](./ip/Meta.list) | Instagram、Facebook、Threads、WhatsApp 等 |
| | [`Reddit.list`](./Reddit.list) | — | Reddit 主站与图床服务 |
| | [`Pixiv.list`](./Pixiv.list) | — | Pixiv 与 Fanbox 相关域名 |
| | [`Naver.list`](./Naver.list) | — | Naver 韩国系核心服务 |
| | [`ForumGame.list`](./ForumGame.list) | — | 巴哈姆特（Bahamut）及关联服务 |
| **游戏与日区** | [`Steam.list`](./Steam.list) | [`ip/Steam.list`](./ip/Steam.list) | Steam 商店、社区与下载服务 |
| | [`Epic.list`](./Epic.list) | — | Epic Games 商店与联机服务 |
| | [`Hoyoverse.list`](./Hoyoverse.list) | [`ip/Hoyoverse.list`](./ip/Hoyoverse.list) | HoYoverse 国际服游戏与对局网关 |
| | [`Niconico.list`](./Niconico.list) | — | Niconico 弹幕视频与直播 |
| | [`DMM.list`](./DMM.list) | — | DMM 平台与游戏服务 |
| **金融与运营商** | [`bybit.list`](./bybit.list) | — | Bybit 交易服务 |
| | [`kark.list`](./kark.list) | — | Krak / Kraken 金融服务 |
| | [`okx.list`](./okx.list) | — | OKX 交易服务 |
| | [`CUniq.list`](./CUniq.list) | — | 中国联通香港（CUniq）服务 |

<details>
<summary>展开复制全部主力 RULE-SET 的 Raw 链接</summary>

```text
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/REJECT.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/AI.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Github.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Cloudflare.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Abroad.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Apple.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Netflix.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Bilibili.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Twitch.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Telegram.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Discord.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/X.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Meta.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Reddit.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Pixiv.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Naver.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ForumGame.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Steam.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Epic.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Hoyoverse.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Niconico.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/DMM.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/bybit.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/kark.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/okx.list
https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/CUniq.list
```

</details>

### 3. 裸 IP / ASN 兜底规则（`rules/ip/`，`RULE-SET`）

以下文件仅包含 `IP-CIDR`、`IP-CIDR6` 与 `IP-ASN` 条目，用于捕获不经域名的直连 IP 流量，引用时请置于域名规则之后并附带 `no-resolve`：

| 规则文件 | 对应主规则 | Raw 订阅链接 |
| :--- | :--- | :--- |
| [`ip/Apple.list`](./ip/Apple.list) | `Apple.list` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ip/Apple.list` |
| [`ip/Bilibili.list`](./ip/Bilibili.list) | `Bilibili.list` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ip/Bilibili.list` |
| [`ip/Cloudflare.list`](./ip/Cloudflare.list) | `Cloudflare.list` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ip/Cloudflare.list` |
| [`ip/Hoyoverse.list`](./ip/Hoyoverse.list) | `Hoyoverse.list` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ip/Hoyoverse.list` |
| [`ip/Meta.list`](./ip/Meta.list) | `Meta.list` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ip/Meta.list` |
| [`ip/Netflix.list`](./ip/Netflix.list) | `Netflix.list` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ip/Netflix.list` |
| [`ip/Steam.list`](./ip/Steam.list) | `Steam.list` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ip/Steam.list` |
| [`ip/Telegram.list`](./ip/Telegram.list) | `Telegram.list` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ip/Telegram.list` |
| [`ip/Twitch.list`](./ip/Twitch.list) | `Twitch.list` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ip/Twitch.list` |
| [`ip/X.list`](./ip/X.list) | `X.list` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ip/X.list` |

---

## 二、小众与日服手游专项规则（`RULE-SET`）

| 游戏名称 | 规则文件 | Raw 订阅链接 |
| :--- | :--- | :--- |
| ネコぱら セカイコネクト | [`NekoparaSekaiConnect.list`](./NekoparaSekaiConnect.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/NekoparaSekaiConnect.list` |
| ステラソラ | [`StellaSoraJP.list`](./StellaSoraJP.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/StellaSoraJP.list` |
| ドラゴンクエストスマッシュグロウ（ドラクエローグライトRPG） | [`DoragonKuesuto.list`](./DoragonKuesuto.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/DoragonKuesuto.list` |
| レリオン：NPCたちの生存記 | [`RELLION-NPC-Survival.list`](./RELLION-NPC-Survival.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/RELLION-NPC-Survival.list` |
| Dragon Village 3 | [`DragonVillage3.list`](./DragonVillage3.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/DragonVillage3.list` |
| メメントモリ（MementoMori: AFKRPG） | [`MementoMori.list`](./MementoMori.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/MementoMori.list` |
| ドットアビス | [`Dottoabisu.list`](./Dottoabisu.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Dottoabisu.list` |
| 無職転生 〜異世界行ったら本気だす〜 【クロエコ】 | [`Kuroeko.list`](./Kuroeko.list) | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Kuroeko.list` |

---

## 三、留档与备用规则

以下规则未纳入默认模板，作为历史留档与单点备用保留，仍可直接按链接引用：

<details>
<summary>展开查看留档规则及 Raw 链接</summary>

| 规则文件 | 格式类型 | Raw 订阅链接 |
| :--- | :--- | :--- |
| [`AppleDirect.list`](./AppleDirect.list) | `RULE-SET` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/AppleDirect.list` |
| [`China.list`](./China.list) | `RULE-SET` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/China.list` |
| [`ChinaDomainSet.list`](./ChinaDomainSet.list) | `DOMAIN-SET` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ChinaDomainSet.list` |
| [`ChinaKeyword.list`](./ChinaKeyword.list) | `RULE-SET` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/ChinaKeyword.list` |
| [`DeepSeek.list`](./DeepSeek.list) | `RULE-SET` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/DeepSeek.list` |
| [`Giffgaff.list`](./Giffgaff.list) | `RULE-SET` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Giffgaff.list` |
| [`Paypay.list`](./Paypay.list) | `RULE-SET` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Paypay.list` |
| [`PrimeVideo.list`](./PrimeVideo.list) | `RULE-SET` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/PrimeVideo.list` |
| [`Speedtest.list`](./Speedtest.list) | `RULE-SET` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Speedtest.list` |
| [`Unity.list`](./Unity.list) | `RULE-SET` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Unity.list` |
| [`qBittorrent.list`](./qBittorrent.list) | `RULE-SET` | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/qBittorrent.list` |

</details>
