# 练习 1：检查空账本和记入第一张车票后的明细。
# 在下面写你的代码
import sys

sys.path.append(".")
from week03.project_ledger_v2.models import Ledger


def test_ledger_empty_list_all():
    ledger_test = Ledger()
    assert ledger_test.list_all() == []


def test_ledger_add_list_all():
    ledger_test = Ledger()
    ledger_test.add(8)
    assert 8 in ledger_test.list_all()
