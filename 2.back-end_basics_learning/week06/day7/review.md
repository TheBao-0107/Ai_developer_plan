# W6D7 批改 · 并发获取 10 个网页标题与第 6 周总结

> 批改日期 2026-12-27　｜　任务页日期 2026-12-26　｜　实际用时 80 分钟

## 总评　✅ 达标

**十组网址、标题和顺序全部正确，无需补做。** 你在[两页观察](task.md#L63)中记录了「开始 Travel → 开始 Mystery → 收到 Mystery → 收到 Travel」。光看前两次开始和第一次收到，就能判断两次等待有重叠。

在 [project_web_titles](../project_web_titles/) 目录用 Python 3.14.7、HTTPX 0.29.0 依次运行 `uv run python sync_titles.py` 和 `uv run python async_titles.py`。两版的输出与 [urls.txt](../project_web_titles/urls.txt)、W6D6 和 W6D7 的运行记录逐项一致。

| 轮次 | 同步 | 异步 | 异步少用的时间 |
|---|---:|---:|---:|
| [你的记录](task.md#L121) | 约 3.80 秒 | 约 0.84 秒 | 约 2.96 秒 |
| 本次直接运行 | 4.14 秒 | 1.57 秒 | 约 2.56 秒 |

差值按取整前的耗时计算。你写的「快了 3 秒」符合你的记录。两轮耗时不同，题目不要求固定提速倍数。

## 逐题

| 项目 | 结果 | 核对情况 |
|---|---|---|
| [单页与两页观察](task.md#L41) | ✅ 通过 | 首项是完整的 Travel 标题。两页日志给出了四件事的先后顺序。 |
| [并发请求](../project_web_titles/async_titles.py#L32) | ✅ 通过 | 正式入口第 47 行只运行十页版。十次请求共用一个客户端，每个网址各一次，退出前全部返回。 |
| [提取与配对](../project_web_titles/async_titles.py#L39) | ✅ 通过 | 另从每份响应的网页源码独立提取标题，十组与脚本输出一致，竖线和站名都保留了。 |
| [整批计时](../project_web_titles/async_titles.py#L33) | ✅ 通过 | 客户端就绪后开始，打印完十组再读时钟，符合题面要求。 |
| [小结 1](task.md#L154) | ✅ 通过 | 结合 [W6D6 的同步解释](../day6/task.md#L187)，你已说清同步版要等前一页处理完，异步版可以提前开始第二次请求。 |
| [小结 2 · 可选](task.md#L158) | ✅ 通过 | 从第二页继续是对的。结合周测第 2 题，你已解释同一生成器共享进度。用你的 [W6D3 生成器](../day3/ex1_logs.py#L3) 验证，取走 Travel 后还剩 **9 页**，从 Mystery 到 History。 |
| 第 6 周总结 | ✅ 已完成 | 周测 4.5 / 5，已读到你在 [notes.md](../../notes.md#L14) 写的本阶段第 2 周回顾。 |

### 为什么 Mystery 第 8 个返回，仍然是第 2 个打印的书签？

我又运行了一次异步版，在内存中记录每次进入和离开 `AsyncClient.get` 的时间。以第一次开始为 0 秒，表里选了三页。这一轮与上表的直接运行分开计时。

| 网页 | 开始调用（秒） | 拿到响应（秒） | 第几个返回 | 第几个打印 |
|---|---:|---:|---:|---:|
| Travel | 0.000 | 0.681 | 1 | 1 |
| Mystery | 0.023 | 1.116 | 8 | 2 |
| Fiction | 0.025 | 0.816 | 2 | 5 |

Travel 等待网络时，事件循环有机会运行其他请求。到 0.027 秒，十次调用都已开始，第一份响应要到 0.681 秒才回来。这一轮 Travel 比 Mystery 先回来，你那轮恰好相反。**两轮都能从「开始 Mystery」早于「收到 Travel」看出等待重叠。**

[第 38 行](../project_web_titles/async_titles.py#L38)里，列表推导式按清单顺序生成十个协程对象，`*` 把它们拆成十个位置参数。全部成功后，`gather` 按传参顺序交回结果。所以第 40 行的网址和第 42 行的响应可以用同一个下标配对。[Python 3.14 · 并发运行任务](https://docs.python.org/zh-cn/3.14/library/asyncio-task.html#asyncio.gather)

**计时有一处小差别。** [同步版](../project_web_titles/sync_titles.py#L19)在退出客户端前停止计时，异步版在退出后才打印并停止计时。异步版多计了关闭客户端的时间，这次单独观察约为 0.67 毫秒。两版都覆盖了题目要求的工作，今后做更精细的比较时可统一这一点。

## 今日薄弱点与答疑

- **还要练多少 HTTPX？** 现阶段能独立说明「谁共用客户端、在哪里等待、结果怎么配回网址」就够用。你在[第 24 行](../project_web_titles/async_titles.py#L24)用括号先等到响应，再读 `.text`，已经解决了小结里的报错。属性访问的优先级高于 `await`，去掉括号就会先在协程对象上找 `.text`，找不到便报错。库的用法以 [HTTPX 异步指南](https://www.python-httpx.org/async/) 和 [Python 运算符优先级](https://docs.python.org/zh-cn/3.14/reference/expressions.html#operator-precedence) 为准。
- **普通文本怎么读成列表？** 先看文件用什么分隔数据。这份清单每行一个网址，用学过的 `with open` 以 UTF-8 读取全文，再对字符串用 `splitlines()`。我实测得到 10 项，第一项末尾没有换行符。直接用 `readlines()` 也能得到列表，但这份文件的每项都保留了换行符，两种方式使用时要留意这点。题面允许直接写网址列表。[Python 3.14 · splitlines](https://docs.python.org/zh-cn/3.14/builtins/stdtypes.html#str.splitlines)
- **什么时候用生成器？** 回看你的[慢帧筛选](../day3/ex2_slow_frame.py#L3)。排查卡顿时，若只想定位第一次超时，检查到 41 毫秒就能停。需要第二次时再接着查 26 和 52。我重跑了这段代码，第一次取值前只检查了前三帧。
- **谁负责进入和退出？** 你在[个人回顾](../../notes.md#L18)里把它和数据类放在了一起。我在内存里去掉 [Capture](../day2/ex1_capture.py#L6) 上的 `@dataclass`，四行输出完全相同。普通 `with` 进入时调用 `__enter__`，成功进入后退出时调用 `__exit__`。数据类目前先掌握字段、默认值和自动初始化即可。[Python 3.14 · with](https://docs.python.org/zh-cn/3.14/reference/compound_stmts.html#the-with-statement) · [数据类](https://docs.python.org/zh-cn/3.14/library/dataclasses.html)

**可选整理**　[项目配置第 6 行](../project_web_titles/pyproject.toml#L6)额外声明了 `asyncio>=4.0.0`。我核对了导入路径，实际使用的是 Python 3.14 的标准库。可以移除这个同名依赖，代码里的 `import asyncio` 仍然要保留。[PyPI 包说明](https://pypi.org/project/asyncio/4.0.0/)

## 明天出题时要加强

W7D1 进入 WSL2 和 Ubuntu。用同一份练习文件核对当前目录、复制位置和改名结果，区分命令在 PowerShell 还是 Ubuntu 里执行。下次写异步函数时，再检查调用者究竟收到了什么。周测饮品题要求返回列表，本项目只要求打印，按各自题面验收。

## 需要补做

无。第 6 周已结项。
