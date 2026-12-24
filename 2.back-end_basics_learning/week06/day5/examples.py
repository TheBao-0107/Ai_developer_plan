import asyncio
from time import perf_counter


def timer(func):
    async def print_time_cost(cost_list: list[int], is_print: bool = False):
        pre_time = perf_counter()
        ret = await func(cost_list)
        print(f"函数耗时为：{perf_counter() - pre_time}")
        if is_print:
            print(f"总耗时为：{ret}")
        return ret

    return print_time_cost

@timer
async def ring(food):
    print("开始计时", food)
    await asyncio.sleep(1)
    print("响铃", food)


async def main():
    noodles = ring("面")
    egg = ring("蛋")
    print("计时器已准备好")
    # await asyncio.gather(noodles, egg)
    await noodles
    await egg


asyncio.run(main())
