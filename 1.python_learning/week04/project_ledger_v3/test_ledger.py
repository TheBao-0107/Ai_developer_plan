import pytest

from models import Ledger


def test_add():
    """添加一笔"""
    test_ledger = Ledger()
    test_ledger.add_record(
        {"date": "2026-11-30", "category": "交通", "amount": 8, "note": "晚班地铁"}
    )
    assert test_ledger.list_all() == [
        {"date": "2026-11-30", "category": "交通", "amount": 8, "note": "晚班地铁"}
    ]


@pytest.fixture
def metro_ledger():
    return Ledger(
        [
            {"date": "2026-11-30", "category": "交通", "amount": 8, "note": "地铁"},
            {"date": "2026-12-01", "category": "餐饮", "amount": 12, "note": "午饭"},
            {"date": "2026-12-02", "category": "交通", "amount": 8, "note": "地铁"},
        ]
    )


def test_delete_same_amount(metro_ledger, monkeypatch):
    """选第二张同名同额车票，保留第一张和中间的午饭。"""
    def choose_second(prompt):
        return "2"

    monkeypatch.setattr("builtins.input", choose_second)
    assert metro_ledger.delete_record("地铁")
    assert metro_ledger.list_all() == [
        {"date": "2026-11-30", "category": "交通", "amount": 8, "note": "地铁"},
        {"date": "2026-12-01", "category": "餐饮", "amount": 12, "note": "午饭"},
    ]


def test_invalid_candidate_keeps_records(metro_ledger, monkeypatch):
    """候选编号 99 超出范围，三笔账应按原顺序保留。"""
    def choose_missing(prompt):
        return "99"

    monkeypatch.setattr("builtins.input", choose_missing)
    with pytest.raises(IndexError):
        metro_ledger.delete_record("地铁")

    assert metro_ledger.list_all() == [
        {"date": "2026-11-30", "category": "交通", "amount": 8, "note": "地铁"},
        {"date": "2026-12-01", "category": "餐饮", "amount": 12, "note": "午饭"},
        {"date": "2026-12-02", "category": "交通", "amount": 8, "note": "地铁"},
    ]


def test_delete_inexistent_note():
    """删除不存在的备注"""
    test_ledger = Ledger()
    test_ledger.delete_record("inexistent_note")
    assert test_ledger.list_all() == Ledger().list_all()


def test_muti_amount_in_a_month():
    """月内有多笔"""
    test_ledger = Ledger(
        [
            {"date": "2026-11-30", "category": "交通", "amount": 8, "note": "晚班地铁"},
            {"date": "2026-12-01", "category": "交通", "amount": 8, "note": "早班地铁"},
            {"date": "2026-12-02", "category": "餐饮", "amount": 12, "note": "午饭"},
        ]
    )
    assert test_ledger.summary_of_month("2026-12") == 20


def test_same_month_different_year():
    """同月、不同年"""
    test_ledger = Ledger(
        [
            {"date": "2026-11-30", "category": "交通", "amount": 8, "note": "晚班地铁"},
            {"date": "2026-12-01", "category": "交通", "amount": 8, "note": "早班地铁"},
            {"date": "2026-12-02", "category": "餐饮", "amount": 12, "note": "午饭"},
        ]
    )
    assert test_ledger.summary_of_month("2026-12") == 20
    assert test_ledger.summary_of_month("2025-12") == 0
