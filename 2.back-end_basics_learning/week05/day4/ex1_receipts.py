# 练习 1 · 找出要附照片的票，整理按备注查询金额的表。
# 在下面写你的代码
entries = [
    {"note": "出租车", "category": "交通", "amount": 28},
    {"note": "地铁", "category": "交通", "amount": 6},
    {"note": "会场午餐", "category": "餐饮", "amount": 18},
]

list_reach_18 = []
for entry in [entry for entry in entries if entry["amount"] >= 18]:
    list_reach_18.append(entry["note"])
print(list_reach_18)

note_amount_dict = {item["note"]: item["amount"] for item in entries}
print(note_amount_dict)
