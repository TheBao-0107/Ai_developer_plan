# 练习 2 · 一起等三张照片
# 在下面写你的代码
import asyncio
from time import perf_counter


async def label(mode: str, sleep_time: float):
    print(f"开始 {mode}")
    await asyncio.sleep(sleep_time)
    print(f"完成 {mode}")
    return f"#{mode}"


async def main():
    pre_time = perf_counter()
    label_list = await asyncio.gather(
        label("夜景", 0.6), label("人像", 0.2), label("风景", 0.4)
    )
    print(f"并发等待 {label_list}")
    print(f"总耗时 {perf_counter() - pre_time}")


asyncio.run(main())
