# Rules 规则订阅目录

所有规则文件均可通过 Raw 链接直接订阅：  
`https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/<文件名>`

> **格式与维护规范**
> - **DOMAIN-SET**：仅包含纯域名/后缀（如 `.youtube.com`），需使用 `DOMAIN-SET,<URL>,<策略>` 引用。
> - **RULE-SET**：标准 Surge 规则集（如 `DOMAIN-SUFFIX,...` / `IP-CIDR,...`），需使用 `RULE-SET,<URL>,<策略>` 引用。
> - **`rules/ip/`**：从服务主规则中拆分出的裸 IP / ASN 兜底规则，建议放在域名规则之后并加 `no-resolve`，避免过早触发本地 DNS 解析。
> - **统一排版与新增规范**：所有规则集统一遵循方案 A 排版与排序标准，新增或维护规则请先查阅 [`rules/AGENTS.md`](./AGENTS.md)。

---

## 一、主力在用规则

### 1. `DOMAIN-SET` 规则（4 个）

| 规则文件 | 用途 | 订阅链接 |
| --- | --- | --- |
| `Amazon.list` | Amazon 服务 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Amazon.list` |
| `Google.list` | Google 服务 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Google.list` |
| `Microsoft.list` | Microsoft 服务 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Microsoft.list` |
| `Youtube.list` | YouTube 服务 | `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Youtube.list` |

### 2. `RULE-SET` 域名与服务规则（26 个）

| 分类 | 规则文件 |
| --- | --- |
| 广告与拦截 | `REJECT.list` |
| AI 与开发 | `AI.list`、`Github.list`、`Cloudflare.list`、`Abroad.list` |
| 交易所与金融 | `bybit.list`、`kark.list`（Krak / Kraken）、`okx.list` |
| Apple 与流媒体 | `Apple.list`、`Netflix.list`、`Bilibili.list`、`Twitch.list` |
| 社交与社区 | `Telegram.list`、`Discord.list`、`X.list`、`Meta.list`、`Reddit.list`、`Pixiv.list`、`Naver.list`、`ForumGame.list` |
| 游戏平台与日区内容 | `Steam.list`、`Epic.list`、`Hoyoverse.list`、`Niconico.list`、`DMM.list` |
| 运营商 | `CUniq.list` |

### 3. `rules/ip/` 裸 IP / ASN 兜底规则（10 个，`RULE-SET`）

建议配合 `no-resolve` 放在域名规则之后：

- `rules/ip/Apple.list`
- `rules/ip/Bilibili.list`
- `rules/ip/Cloudflare.list`
- `rules/ip/Hoyoverse.list`
- `rules/ip/Meta.list`
- `rules/ip/Netflix.list`
- `rules/ip/Steam.list`
- `rules/ip/Telegram.list`
- `rules/ip/Twitch.list`
- `rules/ip/X.list`

---

## 二、自玩手游专项规则（8 个，`RULE-SET`）

1. **ネコぱら セカイコネクト（NekoparaSekaiConnect）**  
   `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/NekoparaSekaiConnect.list`

2. **ステラソラ（StellaSoraJP）**  
   `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/StellaSoraJP.list`

3. **ドラゴンクエストスマッシュグロウ ドラクエローグライトRPG（DoragonKuesuto）**  
   `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/DoragonKuesuto.list`

4. **レリオン：NPCたちの生存記（RELLION-NPC-Survival）**  
   `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/RELLION-NPC-Survival.list`

5. **Dragon Village 3**  
   `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/DragonVillage3.list`

6. **メメントモリ（MementoMori: AFKRPG）**  
   `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/MementoMori.list`

7. **ドットアビス（Dottoabisu）**  
   `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Dottoabisu.list`

8. **無職転生 〜異世界行ったら本気だす〜 【クロエコ】（Kuroeko）**  
   `https://raw.githubusercontent.com/AMEKIN/Surge/refs/heads/main/rules/Kuroeko.list`

---

## 三、留档 / 备用通用规则（11 个）

以下规则当前未在主力配置中启用，作为留档保留：

- `AppleDirect.list`
- `China.list`、`ChinaDomainSet.list`（`DOMAIN-SET`）、`ChinaKeyword.list`
- `DeepSeek.list`
- `Giffgaff.list`
- `Paypay.list`
- `PrimeVideo.list`
- `Speedtest.list`
- `Unity.list`
- `qBittorrent.list`
