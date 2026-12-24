# 练习 1 · 逐张识别
# 在下面写你的代码
import asyncio
from time import perf_counter

async def label(mode: str, sleep_time: float):
    print(f"开始 {mode}")
    await asyncio.sleep(sleep_time)
    print(f"完成 {mode}")
    return f"#{mode}"


async def main():
    label_list = []
    pre_time = perf_counter()
    label_list.append(await label("夜景", 0.6))
    label_list.append(await label("人像", 0.2))
    label_list.append(await label("风景", 0.4))
    print(f"逐个等待 {label_list}")
    print(f"总耗时 {perf_counter()-pre_time}")

asyncio.run(main())
