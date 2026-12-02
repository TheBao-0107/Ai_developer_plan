# 可选挑战：检查给通勤账加一张车票后，两本账的明细各是什么。
# 在下面写你的代码
# 在下面写你的代码
import sys

sys.path.append(".")
from week03.project_ledger_v2.models import Ledger, Record


def test_separate_ledgers():
    traffic_ledger = Ledger()
    weekend_ledger = Ledger()
    traffic_ledger.add(Record(10, "bus"))
    assert len(traffic_ledger.list_all()) == 1
    assert len(weekend_ledger.list_all()) == 0
