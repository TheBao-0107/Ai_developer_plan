# 练习 2：读取借用单并显示明细，分别处理文件缺失和格式损坏。
# 在下面写你的代码
import json

try:
    with open("loans.json", "r", encoding="utf-8") as f:
        record_list = json.load(f)
        for record in record_list:
            print(f"{record['item']} 借用 {record['days']} 天")
except FileNotFoundError:
    print("找不到借用单")
except json.decoder.JSONDecodeError:
    print("借用单格式有误")
