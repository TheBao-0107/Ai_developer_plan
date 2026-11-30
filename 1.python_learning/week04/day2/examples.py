from pathlib import Path
import json


def summary_num():
    """两数相加之和打印"""
    is_input_illegal = True
    while is_input_illegal:
        try:
            numA = int(input("请输入数字A：\n"))
            numB = int(input("请输入数字B：\n"))
        except ValueError:
            print("输入错误，请输入正确的整数")
        else:
            is_input_illegal = False
            print(f"最终结果：{numA + numB}")


def read_cats_and_dogs():
    """读取猫狗文件并打印"""
    try:
        cats_text = Path("cats.txt").read_text(encoding="utf-8")
        dogs_text = Path("dogs.txt").read_text(encoding="utf-8")
    except FileNotFoundError:
        # print("找不到文件名，请检查执行目录位置是否正确")
        pass
    else:
        print(cats_text)
        print(dogs_text)
    finally:
        print("打印完成")


def dump_favourite_number():
    """存储用户输入的最喜欢的数"""
    try:
        number = int(input("请输入你最喜欢的数字："))
    except ValueError:
        print("输入错误，请输入正整数")
    else:
        Path("favourite_number.txt").write_text(json.dumps(number), encoding="utf-8")


def load_favourite_number():
    """加载用户最喜欢的数"""
    try:
        path = Path("favourite_number.txt").read_text(encoding="utf-8")
    except FileNotFoundError:
        print("最喜欢的数不存在")
    else:
        print(json.loads(path))


if __name__ == "__main__":
    # summary_num()
    # dump_favourite_number()
    # load_favourite_number()
    read_cats_and_dogs()
