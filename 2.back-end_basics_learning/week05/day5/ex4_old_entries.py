# 可选挑战：导入两张同名的旧票
# 在下面写你的代码
from dataclasses import dataclass


@dataclass
class Record:
    """单笔帐类"""

    category: str
    date: str
    amount: int
    note: str = "待补"


old_entries = [
    {"date": "2026-11-30", "category": "办公", "amount": 8, "note": "打印"},
    {"date": "2026-12-01", "category": "办公", "amount": 5, "note": "打印"},
]

entries = [
    Record(entry["category"], entry["date"], entry["amount"], entry["note"])
    for entry in old_entries
]

for entry in entries:
    print(f"{entry.date} | {entry.category} | {entry.amount} 元 | {entry.note}")
