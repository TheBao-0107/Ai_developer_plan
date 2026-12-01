# 练习 1：把活动室的借用记录保存到 JSON 文件，显示记录数。
# 在下面写你的代码
import json

loans_record_list = [{"item": "雨伞", "days": 3}, {"item": "充电线", "days": 1}]
with open("loans.json", "w", encoding="utf-8") as f:
    json.dump(loans_record_list, f, indent="  ", ensure_ascii=False)

with open("loans.json", "r", encoding="utf-8") as f:
    record_list = json.load(f)
    print(f"已保存 {len(record_list)} 条借用记录")
