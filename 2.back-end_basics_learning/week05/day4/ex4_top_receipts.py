# 可选挑战 · 每个类别挑出一张金额最高的票。
# 在下面写你的代码
entries = [
    {"note": "出租车", "category": "交通", "amount": 28},
    {"note": "地铁", "category": "交通", "amount": 30},
    {"note": "会场午餐", "category": "餐饮", "amount": 18},
]
# 只考虑同一类别内金额各不相同的情况。
sorted_entries = sorted(entries, key=lambda entry: entry["amount"])
# 先把每个类别的最高金额和对应的类别用字典表示出来
category_highest_amount_dict = {}
for entry in sorted_entries:
    category_highest_amount_dict[entry["category"]] = entry["amount"]

print(
    {
        entry["category"]: entry["note"]
        for entry in entries
        if entry["amount"] == category_highest_amount_dict[entry["category"]]
    }
)
