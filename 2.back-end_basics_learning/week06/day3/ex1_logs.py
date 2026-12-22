# 练习 1 · 先看首条，再看余下日志
# 在下面写你的代码
def logs(log_list: list[str]):
    for log in log_list:
        yield log


test = logs(["打开相机", "开始预览", "对焦完成"])
print(f"首条 {next(test)}")
for log in test:
    print(f"后续 {log}")
