# 练习 1：统计每个支出类别出现的笔数。
# 在下面写你的代码


def category_counts(category_list: list[str]) -> dict[str, int]:
    ret_dict = dict()
    for category in category_list:
        ret_dict[category] = ret_dict.get(category, 0) + 1
    return ret_dict

print(category_counts(["通勤", "午饭", "通勤"]))