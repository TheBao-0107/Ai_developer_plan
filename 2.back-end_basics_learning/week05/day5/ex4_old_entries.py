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
    Record("办公", "2026-11-30", 8, "打印"),
    Record("办公", "2026-12-01", 5, "打印"),
]

for entry in old_entries:
    print(f"{entry.date} | {entry.category} | {entry.amount} 元 | {entry.note}")
