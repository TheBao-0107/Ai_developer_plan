# W4D1 挑战：按 task.md 读入手写的 raw_list.txt，去掉空行和首尾空格后写入 clean_list.txt。
# 在下面写你的代码
from pathlib import Path

lines = Path("raw_list.txt").read_text(encoding="utf-8").splitlines()
len_lines = len(lines)
for index in range(len(lines)):
    lines[index] = lines[index].strip()

while "" in lines:
    lines.remove("")

new_text = ""
for index in range(len(lines)):
    if index != len(lines) - 1:
        new_text += lines[index] + "\n"
    else:
        new_text += lines[index]
Path("clean_list.txt").write_text(new_text, encoding="utf-8")
cleaned_lines = Path("clean_list.txt").read_text(encoding="utf-8").splitlines()
print(f"原有 {len_lines} 行，整理后 {len(cleaned_lines)} 件")
