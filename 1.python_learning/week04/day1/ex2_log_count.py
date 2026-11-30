# W4D1 练习 2：按 task.md 每次运行向 camera.log 追加两行标签，再读出整个文件统计总行数和 timeout 行数。
# 在下面写你的代码
from pathlib import Path

with open("camera.log", "a", encoding="utf-8") as f:
    f.write("preview\ntimeout\n")

path_lines = Path("camera.log").read_text(encoding="utf-8").splitlines()
timeout_count = 0
for line in path_lines:
    if line == "timeout":
        timeout_count += 1
print(f"共 {len(path_lines)} 行，timeout {timeout_count} 行")
