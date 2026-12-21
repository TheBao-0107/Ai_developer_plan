# 练习 2：对比试拍正常结束和一帧超时时的退出日志，在外层捕获异常。
# 在下面写你的代码
from dataclasses import dataclass


@dataclass
class Capture:
    """相机数据类"""

    time_list: list[int]

    def __enter__(self):
        print("进入试拍")
        return self

    def __exit__(self, exc_type, exc, tb):
        if not exc:
            print("正常退出")
        else:
            print("异常退出")


try:
    for time_cost in ["24", "超时"]:
        with Capture([]) as f:
            print(f"执行 {time_cost}")
            f.time_list.append(int(time_cost))
            print(f.time_list)
except ValueError:
    print("外层捕获 ValueError")
finally:
    print("试拍结束")
