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
        try:
            for record in self.list_all():
                if record["note"] == note:
                    self.ledger.remove(record)
        except ValueError:
            print("找不到这笔账")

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
