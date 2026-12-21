# W6D2 · 用上下文管理器记录相机试拍

> 计划日期 2026-12-08（周二）　｜　实际日期 2026-12-21（周一）　｜　预计用时 60 分钟
>
> **学习资料**　Python 3.14 官方中文文档 · [读写文件](https://docs.python.org/zh-cn/3.14/tutorial/inputoutput.html#reading-and-writing-files) · [上下文管理器](https://docs.python.org/zh-cn/3.14/reference/datamodel.html#with-statement-context-managers) · [`with` 语句](https://docs.python.org/zh-cn/3.14/reference/compound_stmts.html#the-with-statement)
>
> 上次你跟踪了装饰器把什么交给调用者。今天换个接收位置，看看 `with … as …` 中的变量拿到了什么。

## 今日目标

- [ ] 能从 `with open(...)` 说清进入代码块时拿到了什么、离开时发生了什么。
- [ ] 能用类写一个上下文管理器，分别追踪正常结束和发生异常时的执行顺序。

## 一、学习（30 分钟）

从仓库根目录在 PowerShell 中进入今天的目录。今天只用模拟数据，无需连接相机。

```powershell
Set-Location .\2.back-end_basics_learning\week06\day2
```

1. **手敲文件示例（10 分钟）**　在 [examples.py](examples.py) 手敲[读写文件](https://docs.python.org/zh-cn/3.14/tutorial/inputoutput.html#reading-and-writing-files)里检查 `f.closed` 的例子。用只读方式打开本目录的 `task.md`，编码用 UTF-8，只读第一行。分别在块内、块外打印 `f.closed`，最后在块外打印读到的标题。运行 `python examples.py`，对照文件对象和标题字符串的状态。
2. **认清两个方法（10 分钟）**　读[上下文管理器](https://docs.python.org/zh-cn/3.14/reference/datamodel.html#with-statement-context-managers)中的 `__enter__` 和 `__exit__`。记下它们各接收几个参数。找出哪个方法的返回值决定 `as` 变量的内容，哪个方法的返回值影响异常能否传到外层。
3. **画两条执行路线（10 分钟）**　看 [`with` 语句](https://docs.python.org/zh-cn/3.14/reference/compound_stmts.html#the-with-statement)中单个管理器的执行步骤，先跳过等价展开代码。假设已经成功进入代码块，分别画出「顺利执行完」和「块内报错，外层捕获」的先后顺序，标出退出方法何时被调用。

**C++ 对照**　如果你熟悉 C++ 的 RAII，可以想想局部对象离开作用域时的清理工作。在 Python 示例中，观察缩进结束后文件是否关闭、变量名是否还能用。

## 二、练习（25 分钟）

每道编程题都能单独运行。按输出含义和事件顺序自查，提示文字和排版自定。时间用完就跳过挑战，留 5 分钟写小结。

### 练习 1 · 一次试拍收到了几帧？（基础，8 分钟）

在 [ex1_capture.py](ex1_capture.py) 里模拟一次试拍。相机记录了两帧耗时，分别是 18 和 40 毫秒。练习让代码块拿到一份能直接使用的数据。

**必做验收**

- [x] 自己用类实现 `__enter__` 和 `__exit__`。进入时打印「进入试拍」，退出时打印「退出试拍」。
- [x] 用 `with … as …` 使用这个类的实例。进入时让 `as` 后的变量拿到一个新的空列表，在块内依次加入两个耗时，并打印这份列表。
- [x] 离开代码块后，根据同一份列表打印帧数。

运行 `python ex1_capture.py`，对照示例自查。

```text
进入试拍
执行 [18, 40]
退出试拍
共 2 帧
```

<details><summary>提示（卡住再看）</summary>

如果第一条日志出现了，添加耗时却失败了，先在块内看一下接收到的值。再回到进入方法，核对它把什么交了出去。

</details>

### 练习 2 · 一帧超时，谁先收到消息？（基础，12 分钟）

把练习 1 的类复制到 [ex2_timeout.py](ex2_timeout.py)，保留练习 1 原文件。现在日志中的耗时是字符串。用同一个类分两次试拍，第一次读到 `"24"`，第二次读到 `"超时"`。练习在退出时判断代码块是否发生异常。

**必做验收**

- [x] 每次都用 `with … as …` 取得空列表。在块内先打印原始内容，再用 `int()` 转换，成功后才把整数加入列表并打印列表。
- [x] 由 `__exit__` 根据收到的异常信息区分「正常退出」和「异常退出」，每次试拍只打印一次退出记录。
- [x] 第二次让 `int("超时")` 实际触发 `ValueError`。让异常传到 `with` 外层，由外层的 `except ValueError` 打印捕获提示。两次试拍结束后打印「试拍结束」。

运行 `python ex2_timeout.py`，对照示例自查。

```text
进入试拍
执行 24
[24]
正常退出
进入试拍
执行 超时
异常退出
外层捕获 ValueError
试拍结束
```

<details><summary>提示（卡住再看）</summary>

如果能看到异常退出，却看不到外层提示，检查捕获异常的位置，再查官方文档中退出方法的返回值有什么作用。

</details>

### 练习 3 · 把异常捕获移到块内（读码，5 分钟）

假设练习 2 的类叫 `Capture`。它进入时打印「进入试拍」并提供一个新空列表，退出时根据收到的异常信息打印「正常退出」或「异常退出」。现在只运行下面这段调用代码。

```python
def count_frames(raw):
    with Capture() as frames:
        try:
            frames.append(int(raw))
        except ValueError:
            print("跳过这一帧")
        return len(frames)

for item in ["24", "超时"]:
    print("调用者收到", count_frames(item))
```

先分别预测两次调用的完整输出，再用自己的类验证。第二次的退出记录和练习 2 一样吗？执行到 `return` 后，退出日志与调用者的打印谁先出现？

**我的答案：**

- 输入 `"24"` 时的输出顺序：进入试拍 正常退出 调用者收到 1
- 输入 `"超时"` 时的输出顺序：进入试拍 跳过这一帧 正常退出 调用者收到 0
- 两次退出的判断依据，以及 `return` 后的执行顺序：第一次退出，全程无异常发生，比较好理解。第二次退出，发生的异常，被with块中的except捕获了，因此__exit__不会收到异常也是正常退出。执行到return后，退出日志先打印，调用者再打印，因为要等待count_frames执行完成，print函数才能知道所要打印的内容。

### 可选挑战 · 相机和预览窗口先关哪个？

有余力再做。在 [ex4_nested.py](ex4_nested.py) 里给自己的管理器加上名称，模拟先打开相机，再打开预览窗口。练习追踪同一个异常经过两层 `with` 的顺序。

**挑战验收**

- [x] 用同一个类嵌套两层 `with`，外层叫「相机」，内层叫「预览」。进入和退出日志都要带名称。
- [x] 在内层尝试将 `"超时"` 转成整数。两层都由各自的退出方法记录异常退出，最后在两层之外捕获一次 `ValueError`。

运行 `python ex4_nested.py`，对照示例自查。

```text
进入 相机
进入 预览
异常退出 预览
异常退出 相机
外层捕获 ValueError
```

## 三、今日小结（5 分钟，自己填）

- 实际用时：60 分钟
- 今天学会了（用试拍的例子说说，两个特殊方法的返回值各影响什么）：enter的返回值可被赋给as后的对象，exit的返回值，可以用来选择某个异常是否要返回True还是False
- 还不太懂的：今天懂了，过几天可能又忘了
- 遇到的报错（贴最后一行）及原因：无

完成后自己用 `git add`、`git commit`、`git push` 提交并推送练习，再对我说 **「批改 W6D2」**。
