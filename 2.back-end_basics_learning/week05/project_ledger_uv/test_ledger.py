# W4+1D5：为记账本编写至少 5 个 pytest 测试，覆盖添加、删除和按月统计。
# 在下面写你的代码
import pytest
from models import Ledger, Record
from pathlib import Path
import json


@pytest.fixture()
def test_ledger():
    try:
        return Ledger(
            [
                Record(
                    record["date"], record["category"], record["note"], record["amount"]
                )
                for record in json.loads(
                    Path("test_data.json").read_text(encoding="utf-8")
                )
            ]
        )
    except json.decoder.JSONDecodeError:
        print("测试数据文件损坏")


def test_add():
    empty_ledger = Ledger()
    empty_ledger.add_record(Record("2026-12-07", "餐饮", "午饭", 14))
    assert [
        {
            "date": record.date,
            "category": record.category,
            "amount": record.amount,
            "note": record.note,
        }
        for record in empty_ledger.list_all()
    ] == [{"date": "2026-12-07", "category": "餐饮", "amount": 14, "note": "午饭"}]


def test_delete(test_ledger):
    test_ledger.delete_record("早饭")
    assert [
        {
            "date": record.date,
            "category": record.category,
            "amount": record.amount,
            "note": record.note,
        }
        for record in test_ledger.list_all()
    ] == [
        {"date": "2026-12-01", "category": "餐饮", "amount": 14, "note": "午饭"},
        {"date": "2026-12-02", "category": "交通", "amount": 2, "note": "公交"},
        {"date": "2026-12-04", "category": "餐饮", "amount": 21, "note": "公交"},
    ]


def test_delete_inexistent(test_ledger):
    test_ledger.delete_record("不存在的note")
    assert [
        {
            "date": record.date,
            "category": record.category,
            "amount": record.amount,
            "note": record.note,
        }
        for record in test_ledger.list_all()
    ] == [
        {"date": "2026-12-01", "category": "餐饮", "amount": 14, "note": "午饭"},
        {"date": "2026-12-02", "category": "交通", "amount": 2, "note": "公交"},
        {"date": "2026-12-02", "category": "餐饮", "amount": 24, "note": "早饭"},
        {"date": "2026-12-04", "category": "餐饮", "amount": 21, "note": "公交"},
    ]


def test_summary(test_ledger):
    assert test_ledger.view_summary("2026-12") == 61


def test_summary_inexistent(test_ledger):
    assert test_ledger.view_summary("2026-11") == 0