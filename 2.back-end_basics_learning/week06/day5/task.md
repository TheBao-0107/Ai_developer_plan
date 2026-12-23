# W6D5 · async/await（二）｜第二张照片什么时候开始识别？

> 计划日期 2026-12-11（周五）　｜　实际日期 2026-12-24（周四）　｜　预计用时 60 分钟
>
> **学习资料**　Python 3.14 官方中文文档 · [并发地运行任务](https://docs.python.org/zh-cn/3.14/library/asyncio-task.html#asyncio.gather) · [运行器](https://docs.python.org/zh-cn/3.14/library/asyncio-runner.html#asyncio.run) · [计时](https://docs.python.org/zh-cn/3.14/library/time.html#time.perf_counter)
>
> **针对：** 上次小结里容易混淆的 `main`、`main()` 和 `asyncio.run`，在手敲例子和练习 3 里各追踪一次。

## 今日目标

- [ ] 用同一组三张照片，分别逐个 `await` 和用 `asyncio.gather` 并发等待，核对两次得到的标签。
- [ ] 用两行日志和两次实测耗时，说明哪些等待重叠了。

## 一、学习（30 分钟）

从仓库根目录进入今天的目录。只用 Python 标准库，所有等待都在本机模拟。

```powershell
Set-Location .\2.back-end_basics_learning\week06\day5
```

### 1. 从你写过的入口开始（5 分钟）

打开[昨天的识别脚本](../day4/ex1_label.py)，从最后一行 `asyncio.run(main())` 由内向外读。

| 写法 | 这一步发生了什么 |
|---|---|
| `main` | 这个名字指向你用 `async def` 定义的协程函数。 |
| `main()` | 调用它，得到一个协程对象。此时还没进入函数体。 |
| `asyncio.run(main())` | 普通函数 `asyncio.run` 管理事件循环，运行刚才创建的协程，最后把它的返回值交给脚本。 |

**C++ 对照**　调用普通 C++ 函数时，通常可以直接跟进函数体。读这里的 Python 协程时，多问一句「这个对象接下来交给谁运行？」

### 2. 手敲两个厨房计时器（15 分钟）

煮面和煮蛋各有一个计时器。为方便观察，都只等 1 秒。把下面的例子手敲到 [examples.py](examples.py)，运行 `python examples.py`。

```python
import asyncio


async def ring(food):
    print("开始计时", food)
    await asyncio.sleep(1)
    print("响铃", food)


async def main():
    noodles = ring("面")
    egg = ring("蛋")
    print("计时器已准备好")
    await asyncio.gather(noodles, egg)


asyncio.run(main())
```

盯住第一次「响铃」。在它出现之前，你看到了几次「开始计时」？

再把 `main` 的最后一行改成两行，先写 `await noodles`，下一行写 `await egg`。重新运行，还是观察第一次响铃前的日志。两次都保留创建对象的两行，只改等待方式。

### 3. 从日志读懂并发（10 分钟）

读页首「并发地运行任务」里 `gather` 的前三段说明即可。对照刚才的实验，抓住三个动作。

1. **创建**　调用两次 `ring`，得到两个协程对象。光把它们存起来，计时器还没开始走。
2. **安排运行**　把两个对象一起交给 `gather`，它会安排二者运行。一个计时器在 `await asyncio.sleep(1)` 处暂停时，事件循环有机会让另一个也开始计时。这里的「并发」就是两段等待可以重叠。
3. **收集结果**　`await asyncio.gather(...)` 在各项都成功后给出一个列表。每项来自对应协程的 `return`，位置按传给 `gather` 的先后排列。把手敲例子恢复成第一版，接住并打印这一次 `await` 得到的列表。想想 `ring` 没有写 `return` 时，每一项会是什么。

最后看一眼你在 [W6D1 写的计时器](../day1/ex2_timer.py)。今天只借用两次 `perf_counter()` 的差值，起点放在整组识别开始前，终点放在拿齐三个标签后。无需再写装饰器。库的用法以页首官方文档为准。

## 二、练习（25 分钟）

相册里有三张互相独立的照片。每次调用传入拍摄模式和模拟等待秒数，文件名只用来标明照片顺序。

| 照片 | 拍摄模式 | 模拟等待 |
|---|---|---|
| A.jpg | 夜景 | 0.6 秒 |
| B.jpg | 人像 | 0.2 秒 |
| C.jpg | 风景 | 0.4 秒 |

**先猜，再写，最后展开示例自查。** 两个脚本都用 `asyncio.run` 启动。输出按含义核对，耗时用本机实测值，不要求固定小数位或提速倍数。提前完成前三题再做挑战，第 55 分钟转入小结。

### 练习 1 · 逐张识别（基础，10 分钟）

在 [ex1_sequential.py](ex1_sequential.py) 练习逐个等待，并测出整组耗时。可以复制[昨天练习 1](../day4/ex1_label.py) 的代码作为起点，保留原文件。

**我的预测**　「开始 人像」会出现在「完成 夜景」之前还是之后？____

**必做验收**

- [ ] 用同一个协程函数处理三种模式。打印「开始」和模式，用 `await asyncio.sleep` 等待传入的秒数，再打印「完成」和模式，返回由 `#` 和模式组成的标签。
- [ ] 按 A、B、C 的顺序逐个 `await`，把实际返回的三个标签收集成列表并打印。可以直接写三次，也可以用循环。
- [ ] 用 `time.perf_counter()` 测量并打印整组耗时，单位为秒。可以沿用之前的 `from time import perf_counter`。

<details><summary>运行 python ex1_sequential.py 后展开示例输出</summary>

```text
开始 夜景
完成 夜景
开始 人像
完成 人像
开始 风景
完成 风景
逐个等待 ['#夜景', '#人像', '#风景']
总耗时 1.21 秒
```

</details>

<details><summary>卡住时看提示</summary>

先让一张照片跑通，看看调用者能否拿到标签。再加另外两张，最后把三次识别一起放进计时范围。

</details>

### 练习 2 · 一起等三张照片（基础，9 分钟）

把练习 1 的代码复制到 [ex2_gather.py](ex2_gather.py)。保留识别函数和计时方式，练习只改变等待方式，比较两次结果。

**我的预测**　这次「开始 人像」会出现在「完成 夜景」之前还是之后？____

**必做验收**

- [ ] 用表中相同的三组数据，按 A、B、C 的顺序把三个识别协程交给同一次 `asyncio.gather`，用 `await` 等待整组完成。
- [ ] 打印这次等待得到的标签列表和整组实测耗时。对照练习 1，核对标签的内容和顺序。
- [ ] 在下方用一句话指出哪两条日志能看出等待发生了重叠，并用它们解释两次耗时的差别。

**我的观察**　逐个等待约 ____ 秒，并发等待约 ____ 秒。日志里我看到 ____，所以 ____。

<details><summary>运行 python ex2_gather.py 后展开示例输出</summary>

这是一次可能的日志顺序。留意最先完成的模式和列表第一项，日志的精确先后不作硬性要求。

```text
开始 夜景
开始 人像
开始 风景
完成 人像
完成 风景
完成 夜景
并发等待 ['#夜景', '#人像', '#风景']
总耗时 0.61 秒
```

</details>

<details><summary>卡住时看提示</summary>

回到厨房计时器的第一版。检查交给 `gather` 的每一项，看看它收到的是还可以等待的协程对象，还是已经取回的标签字符串。

</details>

### 练习 3 · 提前创建就能一起跑吗？（读码，6 分钟）

同事说「两个协程对象都提前建好了，所以两次等待会重叠」。先独立预测，再运行验证。

```python
import asyncio


async def load(page):
    print("开始", page)
    await asyncio.sleep(0.2)
    print("完成", page)
    return page


async def main():
    front = load("封面")
    back = load("封底")
    print("准备好了")
    return [await back, await front]


print(asyncio.run(main()))
```

**我的答案：**

- 按顺序写出完整输出，包括最后一行。

```text

```

- 我同意同事的说法吗？是哪一个表达式先让 `load` 的函数体开始执行？
- 最后一行中，`main()` 交给 `asyncio.run` 的是什么？`asyncio.run` 交给 `print` 的又是什么？

### 可选挑战 · 封面优先

复制练习 2 到 [ex4_cover.py](ex4_cover.py)。A 是相册封面，必须先拿到它的标签才能开始识别内页 B 和 C。练习把逐个等待和并发等待用在同一个流程里。

**挑战验收**

- [ ] 保留三张照片的输入和日志。A 完成后立即打印封面标签，再用一次 `asyncio.gather` 并发等待 B 和 C。
- [ ] 打印按 B、C 排列的内页标签和从 A 开始到全部完成的总耗时。

运行 `python ex4_cover.py`。示例输出省略了每张照片的开始和完成日志。

```text
封面 #夜景
内页 ['#人像', '#风景']
总耗时 1.01 秒
```

## 三、今日小结（5 分钟，自己填）

- 实际用时：　分钟
- 今天学会了（用练习 2 解释，如何知道哪个标签属于 A.jpg）：
- 还不太懂的：
- 遇到的报错（贴最后一行）及原因：

完成后自己用 `git add`、`git commit`、`git push` 提交并推送练习，再对我说 **「批改 W6D5」**。
