# W4D4 · 用 pytest 给记账本 v2 补测试

> 计划日期：2026-11-26（周四）　｜　实际日期：2026-12-02（周三）
> 教材：《Python 编程：从入门到实践（第 3 版）》第 11 章　｜　预计用时：60 分钟

## 今日目标

- [ ] 能写一个 pytest 能找到的测试，用 `assert` 检查自己写过的方法返回了什么。
- [ ] 能让两个测试通过同一个夹具各自拿到一本新的账本。

## 一、学习（约 30 分钟）

1. **准备终端（5 分钟）。** 在 PowerShell 运行下面三行。今天所有命令都从 `1.python_learning` 目录执行，这样测试可以导入第 3 周的项目。

   ```powershell
   cd D:\Code\Ai_developer_plan\1.python_learning
   python -m pip install pytest
   python -m pytest --version
   ```

   我的版本输出：pytest 9.2.0

2. **阅读与手敲（20 分钟）。** 阅读第 11 章中测试函数、断言、测试类和夹具的部分。在本日的 `examples.py` 手敲一个书里的测试函数，运行下面的命令。把一处期望值改错再跑，找到报告里显示实际值和期望值的那一行，然后恢复并重跑。

   ```powershell
   python -m pytest -q week04/day4/examples.py
   ```

   我的失败报告（贴出比较两个值的那一行）：我的example文件用来写测试的类了，测试文件必须test_开头，以下是我的test_cities.py故意改错后跑出的测试结果：AssertionError: assert 'Santiago, Ch...ation 5000000' == 'Santiago, Ch... population 5'

3. **认清测试入口（5 分钟）。** pytest 默认会寻找 `test_*.py` 等测试文件，收集其中以 `test_` 开头的函数。测试类以 `Test` 开头，里面的测试方法也以 `test_` 开头。夹具是用 `@pytest.fixture` 标记的函数，测试通过同名形参取得它准备的数据。具体用法以官方文档为准。[pytest 入门](https://docs.pytest.org/en/stable/getting-started.html) · [夹具](https://docs.pytest.org/en/stable/how-to/fixtures.html)

## 二、练习（约 25 分钟）

打开 [你写的记账本模型](../../week03/project_ledger_v2/models.py)。编程题都在当天的测试文件中完成，可以用 `from week03.project_ledger_v2.models import Ledger, Record` 导入。每题的示例输出只列 pytest 摘要中的通过数，耗时以实测为准。

### 练习 1（基础）· 新账本和第一张车票 → `test_ex1_details.py`

**针对：直接使用方法返回的列表。** 写两个独立的测试函数。

1. 刚建好的空账本，调用 `list_all()` 应得到空列表。
2. 另建一本账，调用 `add()` 记入一笔 8 元地铁费。核对 `list_all()` 返回的列表恰好包含刚加入的那条记录。

运行 `python -m pytest -q week04/day4/test_ex1_details.py`。示例输出（节选）

```text
2 passed
```

- [x] 两个测试各自建账，单独运行任意一个也能通过。
- [x] 断言直接检查方法返回的列表，能发现漏加一条或多加一条记录。

### 练习 2（基础）· 一张地铁票，两种续记方式 → `test_ex2_totals.py`

写一个夹具，每次准备一本已有 **8 元交通费** 的账本。再写一个测试类，里面放两个测试方法，两者都通过形参取得这本账。

| 测试情境       | 对 `summary_by_category()` 返回结果的要求 |
| ---------- | --------------------------------- |
| 又花 5 元坐公交  | 只有「交通」一个类别，共 13 元                 |
| 又花 12 元吃午饭 | 「交通」仍是 8 元，「餐饮」是 12 元             |

运行 `python -m pytest -q week04/day4/test_ex2_totals.py`。示例输出（节选）

```text
2 passed
```

- [x] 初始地铁费只在夹具里准备一次，每个测试都从 8 元起步。
- [x] 两个测试分别断言完整的分类汇总字典，调换测试方法的顺序仍能通过。

### 练习 3（看代码说结果）· 延长雨伞的借期

沿用 W4D3 的借用单。假设文件里第一条是借期 3 天的雨伞，从今天的终端目录运行下面的测试。先写预测。

```python
import json


def test_umbrella_days():
    with open("week04/day3/loans.json", encoding="utf-8") as loan_file:
        loans = json.load(loan_file)
    desk_copy = loans
    desk_copy[0]["days"] = 5
    assert loans[0]["days"] == 3
```

1. 测试通过还是失败？断言实际比较哪两个数？解释 `desk_copy = loans` 对结果的影响。
2. 此时文件里雨伞的借期是几天？说说 `json.load` 在这段代码里接收什么、返回什么。

**我的答案：**

1. 失败，断言实际比较的是5和3，desk_copy = loans这段代码会使得desk_copy和loans指向同一个数据，那么desk_copy改变时，loans这个变量和第六行的json.load当时的结果对应的变量就会改变，但不会改变loans.json这个文件的内容。
2. 此时文件里雨伞的借期还是三天，json.load接受的是文件对象，函数从中读取 JSON 文本，返回一个每个元素都是个字典的列表

### 挑战（可选）· 两本空账会串账吗？ → `test_ex4_separate_ledgers.py`

有余时写一个测试，重现 W3D6 出过的边界情况。在同一个测试中分别新建「通勤」和「周末」两本空账，只给通勤账加一张车票。用两本账各自的明细验证这张票只出现在通勤账上。

运行 `python -m pytest -q week04/day4/test_ex4_separate_ledgers.py`。示例输出（节选）

```text
1 passed
```

- [x] 两本账都在调用 `add()` 前建好，建账时使用默认参数。
- [x] 如果两本账共用同一个明细列表，这个测试就会失败。

**最后自查。** 运行 `python -m pytest -q week04/day4`，把最后一行贴在这里。完成两道基础题应有 4 个测试通过，含挑战则是 5 个。

我的运行结果：11 passed in 0.02s

## 三、今日小结（5 分钟，自己填）

- 实际用时：80 分钟
- 今天学会了：pytest测试以及夹具，函数测试，类测试
- 还不太懂的：知识量有点大
- 遇到的报错及原因：无

完成后自行提交练习，再说 **「批改 W4D4」**。
