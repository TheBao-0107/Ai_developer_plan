# W5D3 · 用 uv 给记账本准备测试环境

> 计划日期 2026-12-02（周三）　｜　实际日期 2026-12-16（周三）　｜　预计用时 60 分钟
>
> **学习资料**　[uv 官方项目指南](https://docs.astral.sh/uv/guides/projects/) · [开发依赖](https://docs.astral.sh/uv/concepts/projects/dependencies/#development-dependencies)
>
> **针对上次的卡点**　练习 3 继续用差旅账单包，判断工作目录和启动方式怎样影响相对导入。

## 今日目标

- [ ] 在 `day3` 初始化一个独立的 uv 项目，用项目环境运行 pytest。
- [ ] 能在项目文件里找到自己添加的开发依赖，并指出它写在哪个文件里。

今天只操作 PowerShell，把结果填在本页。周末再动记账本代码。

## 一、学习与准备（约 30 分钟）

### 1. 检查或安装 uv（约 10 分钟）

在 PowerShell 里手敲第一条命令。能看到版本号就跳过安装。

```powershell
uv --version
```

如果提示找不到 `uv`，按 [Windows 安装指南中的 WinGet 小节](https://docs.astral.sh/uv/getting-started/installation/#winget)执行下面这条命令。安装后重新打开 PowerShell，再试一次 `uv --version`。如果用的是 VS Code 集成终端，可能需要重启 VS Code。

```powershell
winget install --id=astral-sh.uv -e
```

**我的 `uv --version` 输出**

```text
uv 0.13.15 (4beab0863 2026-12-12 x86_64-pc-windows-msvc)
```

### 2. 带着问题读文档（约 15 分钟）

1. 看[项目结构](https://docs.astral.sh/uv/guides/projects/#project-structure)和[在项目里运行命令](https://docs.astral.sh/uv/guides/projects/#running-commands)。留意 `pyproject.toml`、`uv.lock` 和 `.venv` 分别用来做什么。
2. 看[开发依赖](https://docs.astral.sh/uv/concepts/projects/dependencies/#development-dependencies)中添加 pytest 的例子。想一想，平时记一笔账和给记账本跑测试，哪个场景需要 pytest？

只读上面几段，手敲命令用本页的练习。文档示例里的其他库今天先跳过。

### 3. 找准目录（约 5 分钟）

```powershell
Set-Location -LiteralPath 'D:\Code\Ai_developer_plan\2.back-end_basics_learning\week05\day3'
Get-Location
```

确认路径以 `week05\day3` 结尾再继续。练习 1、2 都留在这里，避免把整个学习仓库初始化成一个项目。

## 二、练习（约 25 分钟）

### 练习 1（基础，约 7 分钟）· 初始化项目

周末重构记账本前，先在这里试一次[最小化初始化](https://docs.astral.sh/uv/concepts/projects/init/#creating-a-minimal-project)。`--bare` 让 uv 跳过示例代码等额外文件。

```powershell
uv init --bare
Get-ChildItem -Force -Name
```

**必做验收**

- [x] `uv --version` 能显示版本号。
- [x] 用 `uv init` 在 `day3` 初始化成功。目录里能同时看到 `task.md` 和 `pyproject.toml`。打开新文件看一眼，留着它和练习 2 对照。

**我的记录**

```text
Initialized project `day3`
pyproject.toml
task.md
```

### 练习 2（基础，约 13 分钟）· 加入 pytest 并验证

这次要让项目记住测试工具。逐条运行，第二条只查版本，今天不用写测试用例。

```powershell
uv add --dev pytest
uv run pytest --version
Get-ChildItem -Force -Name
```

**必做验收**

- [x] 用 `uv add --dev pytest` 把 pytest 加为开发依赖。
- [x] `uv run pytest --version` 显示 `pytest` 和版本号。按本机实际版本核对。
- [x] 对照操作前后的项目文件，指出哪个文件声明了你主动添加的开发依赖，摘出含 `pytest` 的那一行。

**我的记录**

```text
pytest 9.2.0.venv
pyproject.toml
task.md
uv.lock
```

- 声明开发依赖的文件名和原文：pyproject.toml的第9行"pytest>=9.2.0",

### 练习 3（看命令说结果，约 5 分钟）· 差旅账单能打印吗？

假设周末把 [W5D2 的差旅账单包](../day2/trip_ledger/ex2_statement.py) 原样放进一个 uv 项目。目录如下，`ex2_statement.py` 仍然用 `from .ex1_balance import func_balance as balance`。这题只做预测，无需复制文件。

```text
ledger_demo/
├── pyproject.toml
└── trip_ledger/
    ├── __init__.py
    ├── ex1_balance.py
    └── ex2_statement.py
```

终端在 `ledger_demo`，分别执行下面两条命令。哪一条能打印账单？另一条会在哪一步出问题？用一句话解释原因。

```powershell
uv run python trip_ledger/ex2_statement.py
uv run python -m trip_ledger.ex2_statement
```

**我的答案：**

> 第一条命令会报错，第二条能打印账单。在import这一步就会出问题，因为直接把.py文件当脚本跑时，它不属于任何包，此时点号没有父包可参照。用-m就是以包内模块方式运行，此时包上下文存在，相对导入生效。

### 挑战（可选，有余时再做）· 核对版本

在 `day3/uv.lock` 里找到 pytest 自己的包记录。把其中的版本号和练习 2 的实测版本对照，写下两者是否一致。

**我的记录：**

> 锁定版本：version = "9.2.0"、实测版本：pytest 9.2.0、对照结果：相同

## 三、今日小结（5 分钟，我自己填）

- 实际用时：60 分钟
- 今天学会了：感觉啥都没学会啊，原理没搞懂，是不需要搞懂吗？流程和一些命令算是了解会用了
- 还不太懂的：今天学的东西都不敢说很懂。
- 遇到的报错（贴最后一行）及原因：无

完成后用 `git status` 核对改动，保留项目配置和锁文件，`.venv` 留在本机。自己完成 `git add`、`git commit` 和 `git push`，再告诉我 **「批改 W5D3」**。
