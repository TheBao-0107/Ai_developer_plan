# 练习 2：查询指定类别的预算，区分零元预算和未设置预算。
# 在下面写你的代码
def budget_lookup(budget_list: dict[str, int], name: str) -> int | None:
    return budget_list.get(name)


print(budget_lookup({"通勤": 80, "外卖": 0}, "通勤"))
print(budget_lookup({"通勤": 80, "外卖": 0}, "外卖"))
print(budget_lookup({"通勤": 80, "外卖": 0}, "电影"))
