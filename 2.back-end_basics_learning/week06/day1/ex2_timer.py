# 练习 2：给车费合计函数加上计时装饰器，再计算两天各自的预算余额。
# 在下面写你的代码
from time import perf_counter

monday_cost = [2, 3, 6]
tuesday_cost = [4, 2]
budget_of_a_day = 20


def decorator1(func):
    def func_ret(cost_list):
        pre_time = perf_counter()
        ret = func(cost_list)
        print(f"耗时 {perf_counter() - pre_time} 秒")
        return ret

    return func_ret


@decorator1
def calculation_func(amount_list: list[int]) -> int:
    """接收一份金额列表，返回合计金额"""
    return sum(amount_list)


print(f"周一剩余 {budget_of_a_day - calculation_func(monday_cost)} 元")
print(f"周二剩余 {budget_of_a_day - calculation_func(tuesday_cost)} 元")
