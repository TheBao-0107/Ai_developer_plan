# 练习 1：忘了写备注的车票
# 在下面写你的代码
from dataclasses import dataclass


@dataclass
class Record:
    """单笔帐类"""

    category: str
    date: str
    amount: int
    note: str = "待补"


record_1 = Record("交通", "2026-12-17", 6)
record_2 = Record("餐饮", "2026-12-17", 18, "工作餐")
for record in [record_1, record_2]:
    print(f"{record.date} | {record.category} | {record.amount} 元 | {record.note}")
