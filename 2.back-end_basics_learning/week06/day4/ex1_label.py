# 练习 1 · 等一张照片的标签
# 在下面写你的代码
import asyncio


async def label(mode: str):
    await asyncio.sleep(0.2)
    return f"#{mode}"


async def main():
    print(f"识别结果 {await label('人像')}")


asyncio.run(main())
