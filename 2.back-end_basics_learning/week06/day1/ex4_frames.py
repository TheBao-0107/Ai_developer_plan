# 可选挑战：复用计时装饰器，筛选相机日志中耗时超过 33 毫秒的帧并核对数量。
# 在下面写你的代码
from time import perf_counter


def decorator1(func):
    def func_ret(cost_list):
        pre_time = perf_counter()
        ret = func(cost_list)
        print(f"筛选耗时 {perf_counter() - pre_time} 秒")
        return ret

    return func_ret


time_cost_data = [18, 40, 33, 40, 21]


@decorator1
def select_func(data: list[int]) -> list[int]:
    return [time_cost for time_cost in data if time_cost > 33]


print(f"{select_func(time_cost_data)}")
