from pathlib import Path

pathA = Path("learning_python.txt")
print(
    pathA.read_text(encoding="utf-8").replace("Python", "C++")
)  # .replace方法不会修改自身

for line in pathA.read_text(encoding="utf-8").splitlines():
    print(line.replace("Python", "C++"))

#############################################################################

name = input("请输入您的姓名：\n")
pathB = Path("guest.txt")
pathB.write_text(name, encoding="utf-8")

file_text = ""
while True:
    name = input("请输入您的名字：\n")
    file_text += name + "\n"
    if name == "q":
        break
    else:
        path = Path("guest_book.txt")
        path.write_text(file_text, encoding="utf-8")
