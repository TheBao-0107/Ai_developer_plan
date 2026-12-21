# 练习 1：用上下文管理器记录一次试拍，核对两帧耗时和退出后的帧数。
# 在下面写你的代码
from dataclasses import dataclass


@dataclass
class Capture:
    """相机数据类"""

    def __enter__(self):
        print("进入试拍")
        return []

    def __exit__(self, exc_type, exc, tb):
        print("退出试拍")


with Capture() as f:
    f.append(18)
    f.append(40)
    print(f"执行 {f}")

print(f"共 {len(f)} 帧")
