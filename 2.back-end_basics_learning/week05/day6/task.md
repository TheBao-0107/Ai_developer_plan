# W5D6 · 重构记账本（上）｜读回旧账，补记一张公交票

> 计划日期 2026-12-05（周六）　｜　实际日期 2026-12-19（周六）　｜　预计用时 150 分钟
>
> **学习资料**　[uv 官方项目指南](https://docs.astral.sh/uv/guides/projects/#project-structure) · [Python 3.14 数据类](https://docs.python.org/zh-cn/3.14/library/dataclasses.html) · [JSON 编码与解码](https://docs.python.org/zh-cn/3.14/library/json.html)
>
> **针对上次的薄弱点**　用自己的账本区分每轮循环取出的整笔记录和收集的字段值，再解释换电脑后 uv 如何恢复测试环境。

## 今日目标

你在整理 12 月的账时，翻到一张漏记的 11 月公交票。账本里已经有一笔备注也叫「公交」。今天要换掉程序里表示一笔账的方式，同时让旧账和新票都能查到。

- [x] 在练习副本中初始化 uv 项目，从 `pyproject.toml` 所在目录启动记账本。
- [x] 用带类型标注的 `@dataclass` 表示一笔账。读入旧账、补记一笔、查看明细时，账本里存的都是同一种数据类实例。

## 一、学习与准备（20 分钟）

1. 打开[练习副本](../project_ledger_uv/)里的 [ledger.json](../project_ledger_uv/ledger.json)、[ledger.py](../project_ledger_uv/ledger.py) 和 [models.py](../project_ledger_uv/models.py)。跟着「查看全部明细」走一遍，找出哪里读取文件、哪里保存明细列表、哪里取出金额显示。
2. 对照 [W5D5 的旧票练习](../day5/ex4_old_entries.py)和官方文档开头的数据类示例。注意你上次定义字段的顺序和这次 JSON 里各个键出现的顺序。
3. 快速复习 uv 指南里的项目结构。今天保留原来的两个模块和菜单。[原版 v3](../../../1.python_learning/week04+1/project_ledger_v3/) 留作对照，所有改动都在 `week05/project_ledger_uv` 里完成。

## 二、周末项目（120 分钟）

### 第一步 · 让副本用自己的项目环境运行（20 分钟）

在 PowerShell 里先确认工作目录。后面的命令都在这里执行。

```powershell
Set-Location -LiteralPath 'D:\Code\Ai_developer_plan\2.back-end_basics_learning\week05\project_ledger_uv'
Get-Location
Get-ChildItem -Name
```

看到 `ledger.py` 和 `ledger.json` 后，按 [uv 最小化初始化](https://docs.astral.sh/uv/concepts/projects/init/#creating-a-minimal-project)和[开发依赖说明](https://docs.astral.sh/uv/concepts/projects/dependencies/#development-dependencies)操作。前两条只需执行一次。

```powershell
uv init --bare
uv add --dev pytest
uv run pytest --version
uv run python ledger.py
```

先用原菜单选 `3` 查看明细，再选 `5` 退出。记住下面两笔账，改完代码还要对照一次。

**必做验收**

- [x] 副本有自己的 `pyproject.toml` 和 `uv.lock`，pytest 已作为开发依赖加入，能查到版本号。
- [x] 能从这个目录用 `uv run` 启动程序，看到下面两笔旧账。今天所有明细都按字段值和录入顺序核对，空格和分隔符可以自定。

```text
2026-12-01 | 餐饮 | 14 元 | 午饭
2026-12-03 | 交通 | 2 元 | 公交
```

**我的记录**　贴出 pytest 版本和实际启动命令。

```text
pytest版本：pytest 9.2.0
实际启动命令：uv run python ledger.py
```

### 第二步 · 把旧账逐笔读成实例（45 分钟）

修改副本里的 `models.py` 和 `ledger.py`。先只跑通「查看全部明细」，用第一步的两行输出核对重构前后有没有串字段。

**必做验收**

- [x] 用标准库 `@dataclass` 定义一笔账。字段 `date`、`category`、`note` 标注为 `str`，`amount` 标注为 `int`。
- [x] 从 `ledger.json` 读取全部记录，逐笔转成独立的实例，按原顺序存入账本。文件里有几笔就处理几笔，可以用普通循环或推导式。
- [x] 用 `uv run python ledger.py` 启动，选 `3`。从实例属性读取并显示四个字段，两行明细与第一步一致。选 `5` 退出。

**自查办法**　如果两次屏幕输出完全相同，怎么知道内部表示换成功了？可以临时打印账本中的第一项，观察它的类型和内容，核对后去掉调试输出。

### 第三步 · 补记一张同名公交票（55 分钟）

继续改造「记一笔账」。沿用原来的菜单和 JSON 文件格式。改好后启动程序，按下面的顺序逐行输入，每行按一次回车。

```text
1
2026-11-30
交通
3
公交
3
5
```

这里第一个 `3` 是票价，第二个 `3` 是查看明细。只补记一次。调试时如果已经写入成功，下一次直接选 `3` 查看。

**示例输出**（只列明细）

```text
2026-12-01 | 餐饮 | 14 元 | 午饭
2026-12-03 | 交通 | 2 元 | 公交
2026-11-30 | 交通 | 3 元 | 公交
```

**必做验收**

- [x] 从菜单接收输入，把新票作为与旧账相同的数据类实例加入账本。
- [x] 保存到副本的 `ledger.json`。文件仍是由三条记录组成的 JSON 数组，每条有原来的四个键，金额是整数。
- [x] 同一次运行中选 `3`，三行明细与示例一致。两张公交票都在，补记的旧票排在最后。

<details><summary>如果保存时报 TypeError，卡住再看</summary>

看一眼传给 `json.dumps` 的列表里面装着什么。对照 [JSON 编码器默认支持的类型表](https://docs.python.org/zh-cn/3.14/library/json.html#json.JSONEncoder)，想想写文件前需要把每笔账整理成什么形式。用学过的字典和循环就能完成。

</details>

**我的运行记录**　贴出补记后实际看到的三行明细。

```text
2026-12-01 | 餐饮 | 14 元 | 午饭
2026-12-03 | 交通 | 2 元 | 公交
2026-11-30 | 交通 | 3 元 | 公交
```

**今天到这里就可以停。** 删除、月合计、重启验证、入口和函数标注整理，以及副本里的 `test_ledger.py`、`test_data.json` 和 `README.md`，都留到 W5D7 一起核对。

## 三、今日小结（10 分钟，自己填）

1. 假设按上面的录入顺序遍历三笔实例，收集所有交通支出的金额。第二轮取出的是哪一整笔账？这一轮向结果列表放入了什么值？最终列表是什么？

   **我的答案：**没听懂你的问题，收集所有交通支出的金额，不就是编辑三笔实例后累加类别为交通对应的金额吗？第二轮取出的是3元这笔账，结果列表是啥玩意？

2. 换到一台装好 uv 和相同版本 Python 的电脑，拉下项目后没有 `.venv`。执行 `uv run pytest --version` 时，uv 从哪里知道项目需要 pytest，在哪里查到锁定的具体版本，又会在哪里准备运行环境？结合今天的版本号解释。

   **我的答案：**不清楚，我是按照流程来走的，原理还是不太熟悉，这个玩意儿到底有没有用？实际工作中这是不是能够自动化？
- 实际用时：60 分钟
- 今天学会了：知道Json.dumps不能dump类型
- 还不太懂的：uv相关还是不熟悉
- 遇到的报错（贴最后一行）及原因：TypeError: Object of type Record is not JSON serializable，Json的dump方法不能dump类型

完成后用 `git status` 核对改动，保留项目配置和锁文件，`.venv` 留在本机。自己完成 `git add`、`git commit`、`git push`，再对我说 **「批改 W5D6」**。
