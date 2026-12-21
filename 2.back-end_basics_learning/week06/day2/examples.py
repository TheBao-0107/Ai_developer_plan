from pathlib import Path

with open("task.md", "r", encoding="utf-8") as f:
    print(f.closed)

print(f.closed)

print(
    Path("task.md").read_text(encoding="utf-8").splitlines()[0]
)  # 我不确定是否有别的方式来读第一行，但目前我只掌握了这一种办法（之前学的）
