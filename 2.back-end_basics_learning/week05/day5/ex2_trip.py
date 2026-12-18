# 练习 2：补齐往返车票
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
record_1.note = "去程地铁"
record_3 = Record("交通", "2026-12-17", 3, "返程公交")
record_all_list = [record_1, record_2, record_3]
for record in record_all_list:
    print(f"{record.note} {record.amount} 元")
print([record.note for record in record_all_list if record.category == "交通"])
