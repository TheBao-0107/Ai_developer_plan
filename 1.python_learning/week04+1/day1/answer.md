# W4+1D1 参考答案 · 怎么让测试替你输入编号？

你已经把测试数据摆成了「地铁、午饭、地铁」。午饭夹在中间，第二张车票在候选清单排第 2，在整本账里排第 3。如果程序用错了位置，查看剩余明细就能发现。下面采用题面的金额，两张车票都是 8 元，午饭是 12 元。

## 从你写的那一行读起

你的草稿写了 `monkeyPatch.setattr("builtins.input", 2)`。运行时先报 `NameError`。测试函数的参数里写上小写的 `monkeypatch`，pytest 才会把这个夹具交给它。

再看第二个参数。程序执行的是 `input("请输入编号")`，所以临时放到 `input` 这个位置上的对象必须能接收提示语、返回回答。整数 `2` 不能被调用。下面的 `choose_second` 就充当这个函数，它收到提示语后返回字符串 `"2"`，和键盘输入的类型一致。传入函数名时不加括号，等账本真正询问编号时才调用它。

## 两个可运行的测试

项目里的测试文件包含以下代码。每个测试都会从夹具取得一份新建的三笔账。第一次阅读时可以先看 `test_delete_same_amount`。[项目测试](../../week04/project_ledger_v3/test_ledger.py)

```python
import pytest

from models import Ledger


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
```

**选择 2。** 备注已经通过 `delete_record("地铁")` 传入，测试只需回答一次候选编号。删除后，两笔预期明细应与原来保留的两笔逐字段相同。比如第一笔的备注仍是「地铁」，午饭的日期仍是 12 月 1 日。即使误删另一张 8 元车票也会使断言失败。

**选择 99。** 你的账本类会抛出 `IndexError`，菜单负责接住并提示。这次直接测试账本类，`with pytest.raises(IndexError)` 表示预期缩进内的调用会抛出该异常。执行走到下面的 `assert`，再检查三笔账是否完整。有了这两个检查，即使程序先误删一笔再报错，测试也能发现。[pytest 异常断言](https://docs.pytest.org/en/stable/how-to/assert.html#assertions-about-expected-exceptions)

**本月的学习重点**是能选对测试数据、写出预期的完整明细。临时替换键盘输入和异常断言是本次演示的扩展用法。测试结束时，pytest 会自动恢复 `input`。[pytest 夹具说明](https://docs.pytest.org/en/stable/how-to/monkeypatch.html#monkeypatching-functions)

在 `1.python_learning/week04/project_ledger_v3/` 目录运行这两个测试：

```powershell
python -m pytest -q test_ledger.py::test_delete_same_amount test_ledger.py::test_invalid_candidate_keeps_records
```
