# 练习 1：用同一叠公交票分别统计总金额和票数。
# 在下面写你的代码
list_bus_ticket = [2, 3, 6]

@staticmethod
def sum_ticket(ticket_list: list[int]) -> int:
    '''打印合计价格'''
    print(f"合计 {sum(ticket_list)} 元")

@staticmethod
def number_ticket(ticket_list: list[int]) -> int:
    '''打印总数'''
    print(f"共 {len(ticket_list)} 张")

@staticmethod
def calculation_func(ticket_list: list[int], statistic_func) -> None:
    """调用者打印一下结果，本函数啥都不干"""
    statistic_func(ticket_list)

calculation_func(list_bus_ticket, sum_ticket)
calculation_func(list_bus_ticket, number_ticket)
