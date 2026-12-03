# 练习 2：用同一份初始账目分别检验两种续记方式的分类合计。
# 在下面写你的代码
import sys

sys.path.append(".")
from week03.project_ledger_v2.models import Ledger, Record
import pytest


@pytest.fixture
def base_ledger():
    """一本已有8元交通费的账本用于测试"""
    return Ledger([Record(8, "交通")])


class TestClass:
    """测试类，里面有两个测试方法，通过形参获取夹具"""

    def test_pay_5_bus(self, base_ledger):
        base_ledger.add(Record(5, "交通"))
        assert base_ledger.summary_by_category()["交通"] == 13
        assert len(base_ledger.summary_by_category().keys()) == 1
        assert base_ledger.summary_by_category() == {"交通": 13}

    def test_pay_12_lunch(self, base_ledger):
        base_ledger.add(Record(12, "餐饮"))
        assert base_ledger.summary_by_category()["交通"] == 8
        assert base_ledger.summary_by_category()["餐饮"] == 12
        assert base_ledger.summary_by_category() == {"交通": 8, "餐饮": 12}
