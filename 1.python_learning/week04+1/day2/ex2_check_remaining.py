# 读取练习账本，核对选择第一张地铁票后保存的两笔完整明细。
# 在下面写你的代码
import json
from pathlib import Path

json_list = json.loads(Path("ledger.json").read_text(encoding="utf-8"))
correct_list = [
    {"date": "2026-12-01", "category": "餐饮", "amount": 12, "note": "午饭"},
    {"date": "2026-12-02", "category": "交通", "amount": 8, "note": "地铁"},
]
assert json_list == correct_list
print("选 1 后，留下的两笔账都对。")
