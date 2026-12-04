# 练习 2：为单行标签加边框，保留正文里的空格。
# 在下面写你的代码
def label_border(tag=None):
    """接受单行标签，去除末尾的换行符后，返回用竖线包住的字符串"""
    if not tag:
        return "||"
    else:
        return "|" + tag.removesuffix("\n") + "|"


print(label_border("  镜头  \n"))
print(label_border("电池 "))
print(label_border("\n"))
