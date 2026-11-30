# W4D1 练习 1：按 task.md 把出发清单写进 packing.txt，再由函数读出各行并返回，在调用处编号打印。
# 在下面写你的代码
from pathlib import Path


def list_line(add):
    """接受文件路径，读出内容，返回由各行组成的列表"""
    return Path(add).read_text(encoding="utf-8").splitlines()


packing_list = ["雨伞", "充电宝", "身份证"]
packing_text = ""
for thing in packing_list:
    packing_text += thing + "\n"
path = Path("packing.txt").write_text(packing_text, encoding="utf-8")

text_lines = list_line("packing.txt")
for index in range(len(text_lines)):
    print(f"{index + 1}. {text_lines[index]}")
print(f"共 {len(text_lines)} 件")
