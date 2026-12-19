from dataclasses import dataclass


@dataclass
class Record:
    """单笔账类"""

    date: str
    category: str
    note: str
    amount: int


class Ledger:
    """账本类"""

    def __init__(self, ledger: list[Record] | None = None) -> None:
        if ledger:
            self.ledger = ledger[:]
        else:
            self.ledger = []

    def add_record(self, record: Record) -> None:
        """记一笔账单"""
        self.ledger.append(record)

    def delete_record(self, note: str) -> None:
        """删一笔账单"""
        about_to_delete_list = []
        for record in self.list_all():
            if record.note == note:
                about_to_delete_list.append(record)
        # note唯一，直接删
        if len(about_to_delete_list) == 1:
            self.list_all().remove(about_to_delete_list[0])
        elif len(about_to_delete_list) == 0:
            print("您输入的备注不存在，请重新输入")
        else:
            for index in range(len(about_to_delete_list)):
                print(f"已为您列出备注为 '{note}' 的账单")
                print(
                    f"账单编号：{index + 1}，账单详情：{about_to_delete_list[index].date} | {about_to_delete_list[index].category} | {about_to_delete_list[index].amount} 元 | {about_to_delete_list[index].note}"
                )
            del_index = int(input("请输入您要删除的账单的编号：\n"))
            if del_index < 1 or del_index > len(about_to_delete_list):
                print("您输入的编号不存在，请重新输入")
            else:
                self.list_all().remove(about_to_delete_list[del_index - 1])

    def list_all(self) -> list[Record]:
        """返回全部的账单"""
        return self.ledger

    def view_summary(self, date: str) -> int:
        """返回对应date的合计支出"""
        sum = 0
        for record in self.list_all():
            if record.date.startswith(date):
                sum += record.amount
        return sum
