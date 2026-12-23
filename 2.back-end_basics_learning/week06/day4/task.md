# W6D4 · async/await（一）｜相机什么时候拿到标签？

> 计划日期 2026-12-10（周四）　｜　实际日期 2026-12-23（周三）　｜　预计用时 60 分钟
>
> **学习资料**　Python 3.14 官方中文文档 · [协程](https://docs.python.org/zh-cn/3.14/library/asyncio-task.html#coroutines) · [休眠](https://docs.python.org/zh-cn/3.14/library/asyncio-task.html#asyncio.sleep) · [运行器](https://docs.python.org/zh-cn/3.14/library/asyncio-runner.html#asyncio.run)
>
> **针对上次的疑问**　从你写过的「苹果」例子出发，分清调用函数时拿到的对象和之后拿到的值。

## 今日目标

- [x] 能指出一个协程函数的函数体从什么时候开始执行，能说清调用和等待各自得到什么。
- [x] 能用 `asyncio` 模拟一次等待，让调用者用返回的标签选出相册。

## 一、学习（30 分钟）

从仓库根目录进入今天的目录。全程用 Python 标准库和模拟数据。

```powershell
Set-Location .\2.back-end_basics_learning\week06\day4
```

### 1. 先看一个熟悉的动作（5 分钟）

回看你[上次的水果例子](../day3/examples.py)。调用 `test_func()` 时，拿到的生成器对象能记住读到了哪里。第一次用 `next(test)` 取值时，才拿到「苹果」。

今天换个问题。称一袋苹果要等一秒，最后只需要一个重量。先看官方文档「协程」开头的 `hello`、`world` 示例和紧接着的单独调用示例，留意哪次能看到函数里的打印。

### 2. 手敲一次称重（12 分钟）

把下面的例子手敲到 [examples.py](examples.py)。先猜「放上苹果」和「开始称重」哪句先出现，再运行 `python examples.py`。

```python
import asyncio


async def weigh():
    print("开始称重")
    await asyncio.sleep(1)
    return 350


async def main():
    pending = weigh()
    print("放上苹果")
    grams = await pending
    print("重量", grams, "克")


asyncio.run(main())
```

### 3. 按实际执行顺序读一遍（13 分钟）

| 读到哪一行                                    | 此时发生了什么                                             |
| ---------------------------------------- | --------------------------------------------------- |
| `async def weigh()` 和 `async def main()` | 定义两个协程函数。和普通函数一样，定义时先不执行函数体。                        |
| `asyncio.run(main())`                    | 从脚本末尾进入异步程序。`asyncio.run` 管理事件循环，让 `main` 开始执行。     |
| `pending = weigh()`                      | 这次调用返回一个协程对象，称重的函数体还没开始。接着执行「放上苹果」那行。               |
| `grams = await pending`                  | 这里才进入 `weigh`，打印「开始称重」。`main` 要等它完成，才能给 `grams` 赋值。 |
| `await asyncio.sleep(1)`                 | 称重暂停约一秒。此时事件循环可以安排其他已准备好的工作。时间到了，它会安排称重继续执行。        |
| `return 350`                             | 称重结束，刚才的 `await` 得到整数 `350`。`main` 用它打印重量。          |

**动手验证**　把「放上苹果」那行移到 `pending = weigh()` 的上一行，运行一次。再把它移到 `grams = await pending` 的下一行，运行一次。观察哪次移动改变了打印顺序，哪行之后才看得到重量。只需观察，不用贴输出。

**C++ 对照**　调用普通 C++ 函数时，你习惯沿着调用直接进入函数体。读今天的 Python 例子时，分别找出「创建称重协程」和「开始执行称重」这两行。用法以页首官方文档为准。

## 二、练习（25 分钟）

每个脚本独立运行，用 `asyncio.run` 启动。按返回值、输出含义和先后顺序自查，排版自定，不用测量耗时。提前做完前三题再选挑战，到第 55 分钟就去写小结。

### 练习 1 · 等一张照片的标签（基础，8 分钟）

在 [ex1_label.py](ex1_label.py) 模拟相机给照片打标签。练习让调用者拿到等待后的字符串。

**必做验收**

- [x] 用 `async def` 定义一个接收拍摄模式的协程函数。用 `await asyncio.sleep(0.2)` 模拟识别，再用 `return` 返回由 `#` 和传入模式组成的标签。
- [x] 在入口协程里传入 `"夜景"`，用 `await` 取得标签，由入口协程打印结果。把输入改成 `"人像"` 再跑一次，标签应随之改变。

运行 `python ex1_label.py`。两次运行的示例输出分别为

```text
识别结果 #夜景
```

```text
识别结果 #人像
```

<details><summary>提示（卡住再看）</summary>

如果屏幕上先出现了标签，接着又出现了 None，检查哪一处在打印，哪一处负责把字符串交回去。

</details>

### 练习 2 · 等标签时，预览在哪一步打开？（基础，11 分钟）

把练习 1 复制到 [ex2_album.py](ex2_album.py)，保留原文件。现在要把 `A.jpg` 放进对应的相册。按下面的对照表选相册，练习把创建协程和等待结果分开写。

| 识别返回的标签 | 相册   |
| ------- | ---- |
| `#夜景`   | 城市夜游 |
| `#人像`   | 朋友合影 |

**必做验收**

- [x] 在识别函数体开头加一条「开始识别」的打印，保留原来的等待和返回逻辑。
- [x] 入口协程先调用一次识别函数，保存这次调用得到的对象。接着打印「打开预览 A.jpg」，然后用 `await` 等待**刚才保存的对象**。
- [x] 根据等到的标签选相册，打印照片名、标签和相册名。只需处理表中两种模式，任选一种方式实现对应关系。

传入 `"夜景"`，运行 `python ex2_album.py`，对照示例输出。改成 `"人像"` 时，最后一行应显示 `#人像` 和「朋友合影」。

```text
打开预览 A.jpg
开始识别
A.jpg #夜景 → 城市夜游
```

<details><summary>提示（卡住再看）</summary>

如果「开始识别」出现两次，数一数你创建了几次识别协程。如果它出现得太早，找出入口里第一次等待发生在哪一行。

</details>

### 练习 3 · 相册的操作记录（读码，6 分钟）

先预测，再运行验证。注意两次打印用的是同一个列表。

```python
import asyncio


async def load_cover(log):
    log.append("读取封面")
    await asyncio.sleep(0.1)
    return "B.jpg"


async def main():
    steps = []
    cover = load_cover(steps)
    steps.append("点开相册")
    print(steps)
    name = await cover
    print(steps)
    print("封面", name)


asyncio.run(main())
```

**我的答案：**

- 执行完 `cover = load_cover(steps)` 时，`cover` 保存的是什么？cover保存是个协程对象
- 执行完 `name = await cover` 时，`name` 保存的是什么？name就是load_cover的返回值“B.jpg”
- 哪一行让 `load_cover` 的函数体开始执行？这能解释两次列表打印的内容吗？第15行，也就是await处；能，因为load_cover用的也是steps这个列表，会在函数中调用.append方法给这个列表尾插字符串。

按顺序写出屏幕上的完整输出。

```text
['点开相册']
['点开相册', '读取封面']
封面 B.jpg
```

### 可选挑战 · 把归档结果交给脚本

把练习 2 复制到 [ex4_receipt.py](ex4_receipt.py)。练习追踪结果怎样从入口协程回到最外层。需要时查阅 [`asyncio.run` 的返回值](https://docs.python.org/zh-cn/3.14/library/asyncio-runner.html#asyncio.run)。

**挑战验收**

- [x] 保留预览和开始识别的提示。把练习 2 最后一行改成由入口协程返回「相册名/照片名」组成的字符串。
- [x] 在协程外接收 `asyncio.run` 的返回值，用它打印归档回执。只拼接文字，无需读写文件。

传入 `"人像"`，运行 `python ex4_receipt.py`，对照示例输出。

```text
打开预览 A.jpg
开始识别
已归档 朋友合影/A.jpg
```

## 三、今日小结（5 分钟，自己填）

- 实际用时：60 分钟
- 今天学会了（用练习 2 解释，为什么先调用识别函数，却先看到「打开预览」）：async开头的函数，叫做协程函数，如果不用await，函数不会走到里面，只会返回一个协程对象。要么就是asyncio.run这个协程函数得到结果，要么就是在另一个协程函数里用await 执行得到结果。
- 还不太懂的：无
- 遇到的报错（贴最后一行）及原因：无

完成后自己用 `git add`、`git commit`、`git push` 提交并推送练习，再对我说 **「批改 W6D4」**。
