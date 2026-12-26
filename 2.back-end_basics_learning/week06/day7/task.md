# W6D7 · 周末项目（下）｜并发获取 10 个网页标题与第 6 周总结

> 计划日期 2026-12-13（周日）　｜　实际日期 2026-12-26（周六）　｜　预计用时 150 分钟，含周总结 20 分钟
>
> **学习资料**　[HTTPX 异步指南](https://www.python-httpx.org/async/) · [Python 3.14 并发运行任务](https://docs.python.org/zh-cn/3.14/library/asyncio-task.html#asyncio.gather)

## 今日目标

昨天你用约 3.34 秒给十个书签配好了标题。今天先看前两个书签，**Travel 的响应还没回来时，程序能开始请求 Mystery 吗？**

- [x] 用一个异步客户端并发请求同一批网页，确认十个标题都配给了正确的网址。
- [x] 比较两版的整批耗时，用前两页的请求记录解释哪些等待能重叠。

## 一、从单页开始（20 分钟）

继续用昨天的 [uv 项目](../project_web_titles/)。保留 [同步版](../project_web_titles/sync_titles.py) 做对照，今天只在 [async_titles.py](../project_web_titles/async_titles.py) 里写代码。HTTPX 已在项目中，无需重新安装。所有命令都在这个目录执行。

```powershell
Set-Location -LiteralPath 'D:\Code\Ai_developer_plan\2.back-end_basics_learning\week06\project_web_titles'
```

读 HTTPX 指南里的 [Making Async requests](https://www.python-httpx.org/async/#making-async-requests) 和 [Opening and closing clients](https://www.python-httpx.org/async/#opening-and-closing-clients)。对照昨天的代码，留意两个变化，具体用法以官方文档为准。

| 昨天的操作            | 今天在协程里怎么做                                                            |
| ---------------- | -------------------------------------------------------------------- |
| 用 `with` 管理同步客户端 | 用 `async with` 管理 `httpx.AsyncClient`。进入和退出时都允许等待。                   |
| 一行取到网页文本         | 先用 `await` 等 `client.get(网址)` 返回响应，再读响应的 `.text`。读这个字符串无需再加 `await`。 |

**手敲试跑**　把官方单次请求示例放进你熟悉的协程入口，用 `asyncio.run` 启动。换成 [urls.txt](../project_web_titles/urls.txt) 的第一行，沿用昨天提取标题的写法。运行下面的命令，确认能读到完整标题。接下来直接扩展这份代码。

```powershell
uv run python async_titles.py
```

```text
Travel | Books to Scrape - Sandbox
```

## 二、周末项目（100 分钟）

### 第一步 · 观察两个请求（35 分钟）

翻开你写的 [W6D5 照片识别](../day5/ex2_gather.py)。当时你打印了「开始」和「完成」。这次也给前两页各记两个时刻，观察请求的先后。

**自查步骤**

1. 只用清单前两行。每次在即将调用异步请求时打印「开始」和网址，拿到响应后打印「收到」和网址。别把创建协程对象的时刻当成请求开始。
2. 用 `asyncio.gather` 一起等这两页。运行脚本，找出「开始 Mystery」和「收到 Travel」谁先出现。记录实际顺序即可，哪页先返回都可以。
3. 核对最终的两组结果。调试信息可以用网址中的分类名简写，正式计时前去掉这些信息。

**结果示例**　这里只展示最终的书签清单，调试信息的顺序留给你观察。

```text
https://books.toscrape.com/catalogue/category/books/travel_2/index.html
Travel | Books to Scrape - Sandbox
https://books.toscrape.com/catalogue/category/books/mystery_3/index.html
Mystery | Books to Scrape - Sandbox
```

**我的观察**　按实际顺序贴四条调试信息，或简记这四件事的先后。

```text
开始Travel-开始Mystery-收到Mystery-收到Travel
```

<details><summary>卡住 10 分钟再看 · 先分清一页和一批各做什么</summary>

对照 W6D5，想想一次照片识别对应今天的哪一步。单页工作结束时，要交给外面什么，才能在所有页面完成后再按书签顺序打印？再检查两次请求用的是不是同一个仍然打开的客户端。

</details>

### 第二步 · 从两页扩到十页（45 分钟）

把输入换成 [完整清单](../project_web_titles/urls.txt)。可以沿用同步版里的网址列表，也可以从文件读取。单页试跑和两页观察都并入最终脚本，只保留一次十页运行。

**必做验收**

- [x] 用 `async with` 管理一个 `httpx.AsyncClient`，十页共用它。用 `await` 和 `asyncio.gather` 并发等待这批请求，客户端关闭前拿齐响应。正式运行时每个网址请求一次。
- [x] 从每页实际返回的 `.text` 提取标题。按清单顺序输出十组网址和完整标题，保留竖线和站名。空白和排版自定。
- [x] 用 `time.perf_counter()` 计时。和[同步版](../project_web_titles/sync_titles.py)一样，网址和客户端准备好后、发起整批请求前开始，十组结果都打印完再停止。输出整批耗时，单位为秒。

**示例输出节选**　抽查第 6、10 组。秒数仅演示格式。

```text
https://books.toscrape.com/catalogue/category/books/music_14/index.html
Music | Books to Scrape - Sandbox
...
https://books.toscrape.com/catalogue/category/books/history_32/index.html
History | Books to Scrape - Sandbox
异步获取 10 页共用 2.18 秒
```

<details><summary>提前预习：把列表里的元素分开传给函数（可选）</summary>

W6D5 里你给 `gather` 逐个传了三个协程对象。如果这次把十个协程对象收进了一个列表，可以先用下面这个小例子试试调用时的 `*`。

```python
labels = ["前摄", "后摄"]
print(labels)
print(*labels)
```

第二次调用会把列表元素分别作为位置参数传入。对照 [Python 教程 · 解包实参列表](https://docs.python.org/zh-cn/3.14/tutorial/controlflow.html#unpacking-argument-lists)。本题不限定传参写法。

</details>

### 第三步 · 先对结果，再比耗时（20 分钟）

在同一网络环境下依次运行两版。昨天的 [十组记录](../day6/task.md) 可供核对。若这次同步请求超时，可以用昨天的实测值并注明来源。遇到超时先确认网页能打开，稍后再试，无需写重试逻辑。

```powershell
uv run python sync_titles.py
uv run python async_titles.py
```

**必做验收**

- [x] 逐行比对两版的十组网址和标题，手动核对即可。如有不同，先定位第一处差异，修正后再比较耗时。
- [x] 记录两版各自的整批耗时，结合第一步的观察回答小结第 1 题。网络情况会影响结果，异步版更慢也照实记录，**不设提速门槛**。

| 版本  | 整批耗时（秒） | 结果核对             |
| --- | ------- | ---------------- |
| 同步  | 3.8     | 本次重跑或沿用 W6D6 记录？ |
| 异步  | 0.8     | 与同步版一致的有几组？      |

**我的异步运行记录**　贴同一轮的十组网址、标题和总耗时。

```text
https://books.toscrape.com/catalogue/category/books/travel_2/index.html
Travel | Books to Scrape - Sandbox
https://books.toscrape.com/catalogue/category/books/mystery_3/index.html
Mystery | Books to Scrape - Sandbox
https://books.toscrape.com/catalogue/category/books/classics_6/index.html
Classics | Books to Scrape - Sandbox
https://books.toscrape.com/catalogue/category/books/philosophy_7/index.html
Philosophy | Books to Scrape - Sandbox
https://books.toscrape.com/catalogue/category/books/fiction_10/index.html
Fiction | Books to Scrape - Sandbox
https://books.toscrape.com/catalogue/category/books/music_14/index.html
Music | Books to Scrape - Sandbox
https://books.toscrape.com/catalogue/category/books/fantasy_19/index.html
Fantasy | Books to Scrape - Sandbox
https://books.toscrape.com/catalogue/category/books/science_22/index.html
Science | Books to Scrape - Sandbox
https://books.toscrape.com/catalogue/category/books/poetry_23/index.html
Poetry | Books to Scrape - Sandbox
https://books.toscrape.com/catalogue/category/books/history_32/index.html
History | Books to Scrape - Sandbox
异步获取 10 页共用 0.8408809000393376 秒
```

## 三、今日小结（10 分钟，自己填）

1. 这次哪一版快了多少秒？结合两页的调试记录，说说同步版和异步版分别要等到什么时候才能开始请求 Mystery。你从哪两条记录判断出等待有没有重叠？

   **我的答案：**快了3秒，async版是并发的，不需要等待上一个请求完成，能和上一个请求并发的请求。一个是耗时，短了很多，还有一个就是我发现用test_print_title打印时，第二个标题的开始日志出现再第一个标题的完成日志前面。

2. **针对：迭代器如何保存读取进度（可选口答）**　假设一个生成器按清单顺序给出十个网址。你用 `next()` 取走第一页做了试跑，接着用 `for` 遍历同一个生成器。循环从哪一页开始，还会拿到几页？为什么？

   **我的答案：**循环会从第二页开始，还会拿到剩下的几页，不会再拿到第一页了。因为到最后一页会触发终止。
- 实际用时：80分钟
- 今天学会了：async with httpx.AsyncClient() as client
- 还不太懂的：把列表中的元素分开传给函数，client并发请求还没有熟练使用（不知道有没有必要），非JSON形式的文件如何读取成list。
- 遇到的报错（贴最后一行）及原因：AttributeError: 'coroutine' object has no attribute 'text'
  
  <sys></sys>:0: RuntimeWarning: coroutine 'AsyncClient.get' was never awaited，原因是因为前面有个await，会先执行链式调用再执行await导致类型不对版 

## 四、第 6 周总结（最后 20 分钟）

1. 对我说 **「第 6 周周总结」**。周测为 2 道概念题、2 道读码题和 1 道小编程题，一次一道，答完再讲评。
2. 自己在 `2.back-end_basics_learning/notes.md` 写本周回顾（首次使用时新建）。可以记下这周哪段代码已经能独立写出来，哪一步还需要看例子。

完成后用 `git status` 核对本周改动，自己完成 `git add`、`git commit`、`git push`，再对我说 **「批改 W6D7」**。
