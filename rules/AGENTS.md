# Surge Ruleset 维护与排版规范（AGENTS.md）

本文件用于约束 `AMEKIN/Surge` 仓库中 `rules/` 及 `rules/ip/` 目录下所有 Surge 规则集的新增、更新、清理与排版整理，确保本地 iCloud 规则库、本仓库以及下游自动转换的 `AMEKIN/Mihomo` 规则集保持长期一致。

---

## 1. 目录结构与文件命名

- `rules/<Service>.list`：服务域名、手游专项及留档规则集。
  - 新增文件统一使用 **PascalCase**（如 `Apple.list`、`Hoyoverse.list`、`Cloudflare.list`）。
  - 既有历史小写文件名（`bybit.list`、`kark.list`、`okx.list`、`qBittorrent.list`）已绑定线上 Raw 订阅链接与策略组状态，**未经明确要求严禁重命名**。
- `rules/ip/<Service>.list`：裸 IP / ASN 兜底规则集，文件名与对应主规则保持一致（如 `Hoyoverse.list` ↔ `ip/Hoyoverse.list`）。
- 本目录仅存放 `.list` 规则集、`README.md` 与本规范文件 `AGENTS.md`，不放置临时备份或脚本。

---

## 2. 语法载体边界（RULE-SET vs DOMAIN-SET）

修改任何既有规则集前，**必须核对其所属语法载体**，严禁混用两种语法（同时影响下游 `AMEKIN/Mihomo` 自动分桶至 `domain/` 或 `classical/`）：

| 加载方式 | 适用范围 | 现行文件 | 允许的规则写法 |
|---|---|---|---|
| `RULE-SET` | 常规服务规则、手游专项、含 `DOMAIN-WILDCARD` / `DOMAIN-KEYWORD` 等扩展规则，以及全部 `ip/*.list` | 其余 44 个主/留档规则 + 全部 10 个 `ip/*.list` | `DOMAIN-SUFFIX,example.com`<br>`DOMAIN,api.example.com`<br>`DOMAIN-WILDCARD,foo-*.example.net`<br>`DOMAIN-KEYWORD,keyword`<br>`IP-CIDR,1.2.3.0/24,no-resolve`<br>`IP-CIDR6,2001:db8::/32,no-resolve`<br>`IP-ASN,12345,no-resolve` |
| `DOMAIN-SET` | 大型纯域名规则集（仅需精确域名与后缀匹配） | `Amazon.list`、`Google.list`、`Microsoft.list`、`Youtube.list`、`ChinaDomainSet.list` | `.example.com`（后缀匹配）<br>`host.example.com`（精确匹配） |

> 严禁向 `DOMAIN-SET` 文件写入 `DOMAIN,`、`DOMAIN-SUFFIX,` 或 `,no-resolve`。

---

## 3. 统一排版规范（方案 A）

### 3.1 基础编码与空白要求
- **编码与换行**：UTF-8（无 BOM），统一 `LF` 换行，文件末尾保留且仅保留 **1 个换行符**。
- **空白控制**：禁止首行空行、禁止行尾空格、禁止连续双空行；顶部文件头与首个子模块之间、相邻子模块之间严格保留 **1 个空行**。
- **语言风格**：注释与标题统一使用简体中文；服务名与专有名词（如 `GitHub`、`YouTube`、`Cloudflare`、`CIDR`、`ASN`、`CDN`、`API`、`WebSocket`）保留标准英文大小写。

### 3.2 顶部文件头（固定 30 个 `=`）

```text
# ==============================
# <服务显示名称>
# ==============================
# 类型: RULE-SET                  （或 DOMAIN-SET / RULE-SET (IP/ASN)）
# 策略: <推荐策略组名>
# 关联: ip/<Service>.list         （仅存在配对文件时填写；ip 文件反写 <Service>.list）
# 说明: <范围边界、刻意排除项或特殊约定，可多行缩进对齐；无特殊说明可省略>
# 更新: YYYY-MM-DD
```

### 3.3 二级子模块标题
- 统一使用 `# --- <子模块名称> ---`（禁止在正文内再次使用 `===` 大横幅）。
- 子模块说明或参考链接紧跟在标题下一行（`# ...` 或 `# 参考: <URL>`），不插空行直接接规则条目。
- 禁止保留没有任何规则（也没有必要注释说明）的空章节。

### 3.4 三套标准模板

**模板 A：`RULE-SET` 服务规则集**

```text
# ==============================
# <服务显示名称>
# ==============================
# 类型: RULE-SET
# 策略: <推荐策略组名>
# 关联: ip/<Service>.list
# 说明: <简要说明服务范围与边界>
# 更新: YYYY-MM-DD

# --- 核心服务 ---
# 参考: https://example.com/docs
DOMAIN-SUFFIX,example.com
DOMAIN-SUFFIX,example.net
DOMAIN,api.partner-cdn.net

# --- 媒体与 CDN ---
DOMAIN-SUFFIX,examplecdn.com
```

**模板 B：`DOMAIN-SET` 服务规则集**

```text
# ==============================
# <服务显示名称>
# ==============================
# 类型: DOMAIN-SET
# 策略: <推荐策略组名>
# 说明: <简要说明服务范围与边界>
# 更新: YYYY-MM-DD

# --- 核心服务 ---
.example.com
.example.net
api.example.org

# --- 区域域名（ccTLD） ---
.example.co.jp
.example.co.uk
```

**模板 C：`rules/ip/` 裸 IP / ASN 兜底规则集**

```text
# ==============================
# <服务显示名称> 裸 IP / ASN 兜底
# ==============================
# 类型: RULE-SET (IP/ASN)
# 策略: <推荐策略组名>
# 关联: <Service>.list
# 说明: 在服务域名规则之后引用，仅匹配裸 IP 连接，不触发 DNS 解析
# 更新: YYYY-MM-DD

# --- 官方 CIDR（IPv4） ---
# 参考: https://example.com/ips-v4
IP-CIDR,203.0.113.0/24,no-resolve

# --- 官方 CIDR（IPv6） ---
IP-CIDR6,2001:db8::/32,no-resolve

# --- 官方 ASN ---
IP-ASN,64496,no-resolve
```

---

## 4. 条目分层与排序规范

1. **同一子模块内按规则类型分层**：
   - `RULE-SET` 服务规则：`DOMAIN-SUFFIX` → `DOMAIN` → `DOMAIN-WILDCARD` → `DOMAIN-KEYWORD` → `IP-CIDR`（仅 `REJECT.list` 及单游独立留档规则特例）
   - `DOMAIN-SET` 服务规则：`.suffix` → `exact`
   - `rules/ip/` 规则：`IP-CIDR` → `IP-CIDR6` → `IP-ASN`
2. **同类型内排序（核心主域置顶 + 其余字母升序）**：
   - 域名规则：各子模块如有核心主域（通常 1–4 个）置顶；其余条目严格按**小写 ASCII 升序**排列。无主域区分的列表全部按字母升序。
   - IP / ASN 规则：`IP-CIDR` 与 `IP-CIDR6` 按网络地址数值升序；`IP-ASN` 按 ASN 整数升序。

---

## 5. 内容维护红线

1. **规则文件内禁止写策略名**：策略仅由引用该规则的配置文件指定。
2. **IP / ASN 强制分离**：主力服务规则中除 `REJECT.list` 预拦截特例外，所有 `IP-CIDR` / `IP-CIDR6` / `IP-ASN` 必须写入 `rules/ip/<Service>.list` 并显式附带 `,no-resolve`。
3. **禁止文件末尾堆叠“某日增量”补丁块**：新增规则必须直接归并入对应语义子模块并重新排序，同时刷新头部 `# 更新: YYYY-MM-DD`。
4. **禁止泛匹配共享云 / CDN 根域名**：严禁直接写入 `amazonaws.com`、`cloudfront.net`、`akamaized.net`、`akamaihd.net`、`fastly.net`、`blob.core.windows.net`、`storage.googleapis.com` 等第三方共享根域；命中此类基础设施时必须使用精确 `DOMAIN` 或高辨识度 `DOMAIN-WILDCARD`。
5. **零重复、零冗余吞并**：同文件内不得存在重复条目，也不得保留已被同文件父级 `DOMAIN-SUFFIX`（或 `.suffix`）覆盖的子域条目。
6. **衍生文件与下游联动**：
   - 修改 `China.list` 后必须运行 `python3 tools/convert_china_domainset.py` 同步刷新 `ChinaDomainSet.list` 与 `ChinaKeyword.list`。
   - 新增或拆分主力规则集及 `rules/ip/*.list` 时，同步更新 `rules/README.md`，并确认下游 `AMEKIN/Mihomo`（`override/clash-party.js` 与 Actions 同步）同步适配。

---

## 6. 提交前校验清单

1. 检查所有改动 `.list` 文件符合 UTF-8 无 BOM、LF、无尾空格、无连续空行、无重复/父域吞并、方案 A 头部与子模块格式。
2. 若修改了 `China.list`，重新执行 `python3 tools/convert_china_domainset.py`。
3. 若涉及默认模板配置引用，使用 `surge-cli --check profiles/Surge-macOS.conf` 与 `surge-cli --check profiles/Surge-iOS.conf` 确认语法无误。
