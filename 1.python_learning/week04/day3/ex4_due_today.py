# 可选挑战：从借用单中筛出今天到期的物品，以 JSON 文本显示名称列表。
# 在下面写你的代码
import json

list_loans = json.loads('[{"item":"雨伞","days":3},{"item":"充电线","days":1}]')
list_due_today = []
for loan in list_loans:
    if loan["days"] == 1:
        list_due_today.append(loan["item"])
print(json.dumps(list_due_today, ensure_ascii=False))
