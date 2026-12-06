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

    def list_all(self):
        """查看全部的账单"""
        return self.ledger
