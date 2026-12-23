# 练习 2 · 等标签时，预览在哪一步打开？
# 在下面写你的代码
import asyncio


async def label(mode: str):
    print("开始识别")
    await asyncio.sleep(0.2)
    return f"#{mode}"


async def main():
    picture_name = "A.jpg"
    pending = label("人像")
    print(f"打开预览 {picture_name}")
    label1 = await pending
    if label1 == "#夜景":
        album = "城市夜游"
    elif label1 == "#人像":
        album = "朋友合影"
    print(f"{picture_name} {label1} → {album}")


asyncio.run(main())
