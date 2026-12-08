# 可选挑战：按原顺序列出尚未设置预算的类别，每个类别只列一次。
# 在下面写你的代码
def missing_budgets(
    category_list: list[str], budgets_list: dict[str, int]
) -> list[str]:
    missing_budgets_category_list = []
    for category in category_list:
        if budgets_list.get(category) == None and (
            category not in missing_budgets_category_list
        ):
            missing_budgets_category_list.append(category)
    return missing_budgets_category_list


print(missing_budgets(["电影", "外卖", "电影", "书"], {"外卖": 0}))
