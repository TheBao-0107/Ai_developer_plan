# W3D7：按 day7/task.md 第二部分写记账本 v2 的菜单，类从 models.py 导入，每个菜单项对应一个函数。
# 在下面写你的代码
from models import Ledger, Record


def add_a_record(ledger):
    """记一笔"""
    record = Record(0, "", "", "")
    amount_str = input("请输入金额（正整数）:\n")
    if not amount_str.isdecimal() or int(amount_str) == 0:
        print("金额无效")
        return False
    record.amount = int(amount_str)
    record.category = input("请输入类别：\n")
    record.note = input("请输入备注：\n")
    record.date = input("请输入日期（YYYY-MM-DD）：\n")
    ledger.add(record)
    print("已记录")
    # category_sum_list[record["category"]] = (
    #     category_sum_list.get(record["category"], 0) + record["amount"]
    # )
    return True


def view_all(ledger):
    """查看全部"""
    if len(ledger.list_all()) == 0:
        print("暂无记录")
    else:
        for index in range(len(ledger.list_all())):
            print(
                f"{index + 1}. {ledger.list_all()[index].date} | {ledger.list_all()[index].category} | {ledger.list_all()[index].amount}元 | {ledger.list_all()[index].note}"
            )
        print(f"共{len(ledger.list_all())}笔")


def summary_with_category(ledger):
    """按类别统计"""
    if len(ledger.summary_by_category()) == 0:
        print("暂无记录")
    else:
        for k, v in ledger.summary_by_category().items():
            print(f"{k}：{v}元")


def exit_ledger():
    """退出"""
    print("已退出")


if __name__ == "__main__":
    ledger_list = Ledger()
    flag = True

    while flag:
        print("1. 记一笔 | 2. 查看全部 | 3. 按类别统计 | 4. 退出")
        select_num = input("请选择：\n")
        if select_num == "1":
            if not add_a_record(ledger_list):
                continue
        elif select_num == "2":
            view_all(ledger_list)
        elif select_num == "3":
            summary_with_category(ledger_list)
        elif select_num == "4":
            flag = False
            exit_ledger()
        else:
            print("无效选项")
