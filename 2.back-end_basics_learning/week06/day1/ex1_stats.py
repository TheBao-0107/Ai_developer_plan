# 练习 1：用同一叠公交票分别统计总金额和票数。
# 在下面写你的代码
list_bus_ticket = [2, 3, 6]


@staticmethod
def calculation_func(ticket_list: list[int], func) -> None:
    """调用者打印一下结果，本函数啥都不干"""
    return func(ticket_list)


print(f"合计 {calculation_func(list_bus_ticket, sum)} 元")
print(f"共 {calculation_func(list_bus_ticket, len)} 张")
