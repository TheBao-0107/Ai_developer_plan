# 练习 2：读取当前目录的值班便签，显示正文，找不到文件时给出提示。
# 在下面写你的代码
from pathlib import Path

try:
    print(Path("shift_note.txt").read_text(encoding="utf-8").rstrip())
except FileNotFoundError:
    print("当前目录没有值班便签")
