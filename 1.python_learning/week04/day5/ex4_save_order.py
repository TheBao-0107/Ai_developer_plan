# 可选挑战：保存补货单，报告品类数和总件数。
# 在下面写你的代码
from pathlib import Path
import json

save_list = [{"item": "镜头盖", "count": 2}, {"item": "电池", "count": 3}]
Path("restock.json").write_text(
    json.dumps(save_list, ensure_ascii=False), encoding="utf-8"
)

count = 0
for save in save_list:
    count += save["count"]

print(f"已保存 {len(save_list)} 种物品，共 {count} 件")
