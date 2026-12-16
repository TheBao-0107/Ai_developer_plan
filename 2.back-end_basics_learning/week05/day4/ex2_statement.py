# 练习 2 · 列出差旅支出类别，按金额从小到大核对明细。
# 在下面写你的代码
entries = [
    {"note": "出租车", "category": "交通", "amount": 28},
    {"note": "地铁", "category": "交通", "amount": 6},
    {"note": "会场午餐", "category": "餐饮", "amount": 18},
]
print({entry["category"] for entry in entries})

for entry in sorted(entries, key=lambda entry: entry["amount"]):
    print(f"{entry['note']} {entry['amount']} 元")
