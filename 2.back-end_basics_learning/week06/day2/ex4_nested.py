# 可选挑战：模拟相机和预览窗口，追踪超时时两层管理器的退出顺序。
# 在下面写你的代码
from dataclasses import dataclass


@dataclass
class TestClass:
    name: str

    def __enter__(self):
        print(f"进入 {self.name}")

    def __exit__(self, exc_type, exc, tb):
        if not exc:
            print(f"正常退出 {self.name}")
        else:
            print(f"异常退出 {self.name}")


try:
    with TestClass("相机"):
        with TestClass("预览"):
            int("超时")
except ValueError:
    print("外层捕获 ValueError")
