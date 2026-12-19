from dataclasses import dataclass


@dataclass
class Record:
    """单笔账类"""

    date: str
    category: str
    note: str
    amount: int


test_list = [
    Record("2026-12-01", "交通", "地铁", 6),
    Record("2026-12-02", "餐饮", "午饭", 18),
    Record("2026-12-03", "交通", "公交", 2),
    Record("2026-12-04", "交通", "共享单车", 4),
]


def note_list(record_list: list[Record], target_category: str) -> list[str]:
    sorted_list = sorted(record_list, key=lambda record: record.amount)
    return [record.note for record in sorted_list if record.category == target_category]


if __name__ == "__main__":
    print(f"查询交通：{note_list(test_list, '交通')}")
    print(f"查询餐饮：{note_list(test_list, '餐饮')}")
    print(f"查询购物：{note_list(test_list, '购物')}")
