class Ledger:
    """账本类"""

    def __init__(self, ledger=None):
        if ledger:
            self.ledger = ledger[:]
        else:
            self.ledger = []

    def add_record(self, record):
        """记一笔账单"""
        self.ledger.append(record)

    def delete_record(self, note):
        """删一笔账单"""
        choose_delete_list = []
        for record in self.list_all():
            if record["note"] == note:
                choose_delete_list.append(record)
        if len(choose_delete_list) == 1:
            self.list_all().remove(choose_delete_list[0])
            return True
        elif len(choose_delete_list) == 0:
            return False
        for index in range(len(choose_delete_list)):
            print(
                f"{index + 1}. {choose_delete_list[index]['date']} | {choose_delete_list[index]['category']} | {choose_delete_list[index]['amount']} 元 | {choose_delete_list[index]['note']}"
            )
        del_index = (
            int(
                input("以为您找到了上述这些帐，您要删除哪一笔？请告诉我您要删除的编号:")
            )
            - 1
        )
        if del_index < 0:
            del_index = len(choose_delete_list) + 1
        self.list_all().remove(choose_delete_list[del_index])
        return True

    def list_all(self):
        """查看全部的账单"""
        return self.ledger

    def summary_of_month(self, month):
        """返回对应年月所有类别加起来的总支出"""
        sum = 0
        for record in self.list_all():
            if record["date"].startswith(month):
                sum += record["amount"]
        return sum
