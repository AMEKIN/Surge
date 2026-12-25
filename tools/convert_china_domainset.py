#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-MITNC-1.1
# Rights-Reserved: TDM reserved under EU 2019/790 Art. 4(3), subject to LICENSE
"""将 rules/China.list 转换为符合方案 A 规范的 ChinaDomainSet.list 与 ChinaKeyword.list。"""
from datetime import date
from pathlib import Path

repo_root = Path(__file__).resolve().parent.parent
source = repo_root / "rules" / "China.list"
domain_set_output = repo_root / "rules" / "ChinaDomainSet.list"
keyword_output = repo_root / "rules" / "ChinaKeyword.list"

BANNER = "# =============================="
UPDATED = date.today().isoformat()

suffix_set: set[str] = set()
exact_set: set[str] = set()
keyword_set: set[str] = set()
unsupported: list[str] = []

for raw_line in source.read_text(encoding="utf-8-sig").splitlines():
    line = raw_line.strip()
    if not line or line.startswith("#"):
        continue

    line = line.split(" //", 1)[0].strip()
    try:
        rule_type, value = (part.strip() for part in line.split(",", 1))
    except ValueError:
        unsupported.append(line)
        continue

    val = value.lower()
    if rule_type == "DOMAIN-SUFFIX":
        suffix_set.add(val.lstrip("."))
    elif rule_type == "DOMAIN":
        exact_set.add(val)
    elif rule_type == "DOMAIN-KEYWORD":
        keyword_set.add(val)
    else:
        unsupported.append(line)

if unsupported:
    details = "\n".join(f"  - {line}" for line in unsupported)
    raise SystemExit(f"发现无法转换的规则，已停止写入：\n{details}")

# 核心主域 .cn 置顶，其余字母升序
sorted_suffixes = sorted(suffix_set, key=lambda x: (0 if x == "cn" else 1, x))
sorted_exacts = sorted(exact_set)
sorted_keywords = sorted(keyword_set)

domain_set_lines = [
    BANNER,
    "# 中国大陆直连域名合集（DOMAIN-SET 留档）",
    BANNER,
    "# 类型: DOMAIN-SET",
    "# 策略: DIRECT",
    "# 说明: 由 tools/convert_china_domainset.py 从 China.list 自动转换生成，请勿手动编辑",
    f"# 更新: {UPDATED}",
    "",
    "# --- 中国大陆后缀与精确域名 ---",
    *[f".{d}" for d in sorted_suffixes],
    *sorted_exacts,
]

keyword_lines = [
    BANNER,
    "# 中国大陆直连关键词兜底（留档）",
    BANNER,
    "# 类型: RULE-SET",
    "# 策略: DIRECT",
    "# 说明: 由 tools/convert_china_domainset.py 从 China.list 自动提取生成，请勿手动编辑",
    f"# 更新: {UPDATED}",
    "",
    "# --- 关键词兜底 ---",
    *[f"DOMAIN-KEYWORD,{k}" for k in sorted_keywords],
]

domain_set_output.write_text("\n".join(domain_set_lines) + "\n", encoding="utf-8")
keyword_output.write_text("\n".join(keyword_lines) + "\n", encoding="utf-8")

print(
    f"已生成：{domain_set_output.relative_to(repo_root)}，"
    f"{len(sorted_suffixes) + len(sorted_exacts)} 条"
)
print(
    f"已生成：{keyword_output.relative_to(repo_root)}，"
    f"{len(sorted_keywords)} 条"
)
