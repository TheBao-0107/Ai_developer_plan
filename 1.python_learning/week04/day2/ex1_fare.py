# 练习 1：读入一笔车费，分别处理有效金额、非正整数金额和无法转成整数的输入。
# 在下面写你的代码
try:
    num = int(input())
except ValueError:
    print("请输入整数元")
else:
    if num <= 0:
        print("金额必须大于零")
    else:
        print(f"已记车费 {num} 元")
