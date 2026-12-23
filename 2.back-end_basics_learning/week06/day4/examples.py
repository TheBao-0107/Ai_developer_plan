import asyncio


async def weigh():
    print("开始称重")
    await asyncio.sleep(1)
    return 350


async def main():
    pending = weigh()
    print("放上苹果")
    grams = await pending
    print("重量", grams, "克")


asyncio.run(main())