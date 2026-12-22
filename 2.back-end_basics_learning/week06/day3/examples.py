# def test_func():
#     yield "苹果"
#     yield "香蕉"
#     yield "西瓜"


# test = test_func()  # 这一步的test对象是一个生成器实例，并不是返回值
# print(next(test))  # 生成器的第一个yield对应的值
# print(next(test))
# print(next(test))

# 现在我懂了，生成器是啥意思。


def reverse(data):
    """生成器，从后往前返回data的各位"""
    index = range(len(data) - 1)
    for index in range(len(data) - 1, -1, -1):
        print(f"准备 {index}")
        yield data[index]
        print(f"继续 {index}")


test = reverse("golf")
print(next(test))
print(next(test))
