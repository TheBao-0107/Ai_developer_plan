# W6D6 · 周末项目（上）｜给 10 个书店书签补上网页标题

> 计划日期 2026-12-12（周六）　｜　实际日期 2026-12-25（周五）　｜　预计用时 150 分钟
>
> **学习资料**　HTTPX 官方文档 [使用 Client](https://www.python-httpx.org/advanced/clients/#usage) · [读取响应文本](https://www.python-httpx.org/quickstart/#response-content)　｜　uv [项目结构](https://docs.astral.sh/uv/guides/projects/#project-structure) · [管理依赖](https://docs.astral.sh/uv/guides/projects/#managing-dependencies)
>
> **今晚只有 60 分钟？** 做到第二部分的「单页自查」就可以先停。下次从同一个脚本继续，完成十页计时。

## 今日目标

昨天你让三张照片逐个等待，用的是自己设定的秒数。今天换成真正的网络请求。你收藏了十个书店分类页，导出的[书签清单](../project_web_titles/urls.txt)里只剩网址。请把每个网址和它的网页标题重新配对。

- [x] 用 uv 给项目添加 HTTPX，用同步客户端取回一页，找出完整标题。
- [x] 按清单顺序处理十页，保留十组网址和标题，记录整批耗时。W6D7 会用同一份清单做对照。

## 一、学习与准备（30 分钟）

### 1. 让项目用上 HTTPX（10 分钟）

在 PowerShell 中进入[项目目录](../project_web_titles/)。确认能看到 `urls.txt`、`examples.py` 和 `sync_titles.py`。今天的命令都在这里执行。

```powershell
Set-Location -LiteralPath 'D:\Code\Ai_developer_plan\2.back-end_basics_learning\week06\project_web_titles'
Get-ChildItem -Name
uv init --bare
uv add httpx
```

后两条只需执行一次。[最小化初始化](https://docs.astral.sh/uv/concepts/projects/init/#creating-a-minimal-project)会保留已有脚本。上周的 pytest 用于测试，今天脚本运行时就要导入 HTTPX，所以这次直接用 `uv add httpx`。

**针对换电脑后如何恢复环境**　打开 `pyproject.toml` 和 `uv.lock`，分别搜索 `httpx`。在锁文件里找到 `name = "httpx"` 所在的软件包，看看紧接着的版本号，稍后和手敲例子的第一行输出核对。

### 2. 提前预习 · 从网址拿到网页文本（20 分钟）

只读页首 HTTPX 文档的 Usage 和 Response Content 两小节。把下面的例子手敲到 [examples.py](../project_web_titles/examples.py)，用 `uv run python examples.py` 运行。这次看的是[书店首页](https://books.toscrape.com/)，不计入十个书签。

```python
import httpx

print(httpx.__version__)
with httpx.Client() as client:
    response = client.get("https://books.toscrape.com/")
    html = response.text

print(html[:500])
```

对照终端看这三步。

1. `client.get(网址)` 发出一次 GET 请求。在这个同步版本里，程序会等到拿回响应，才继续执行下一行。
2. `response` 是响应对象，`response.text` 是网页源码字符串。退出 `with` 时客户端关闭，已经读到的字符串仍然可以用。
3. 在输出里找到 `<title>` 和 `</title>`。浏览器标签页显示的标题就在这两个标记之间。这里只打印开头 500 个字符方便观察，正式提取时用完整文本。

**我的记录**　运行命令和实际输出的版本号，以及锁文件里查到的版本号。

```text
0.29.0（锁文件里查到的版本号也是0.29.0）
<!DOCTYPE html>
<!--[if lt IE 7]>      <html lang="en-us" class="no-js lt-ie9 lt-ie8 lt-ie7"> <![endif]-->
<!--[if IE 7]>         <html lang="en-us" class="no-js lt-ie9 lt-ie8"> <![endif]-->
<!--[if IE 8]>         <html lang="en-us" class="no-js lt-ie9"> <![endif]-->
<!--[if gt IE 8]><!--> <html lang="en-us" class="no-js"> <!--<![endif]-->
    <head>
        <title>
    All products | Books to Scrape - Sandbox
</title>

        <meta http-equiv="content-type" content="text/html; charset=UTF-8" /

```

## 二、同步版项目（110 分钟）

### 第一步 · 单页自查（30 分钟）

在 [sync_titles.py](../project_web_titles/sync_titles.py) 里先处理[第一个书签](https://books.toscrape.com/catalogue/category/books/travel_2/index.html)。你可以先用下面这段短文本试一试，确认自己能取出标题，再换成实际请求得到的网页。

```html
<head><title>  周末书单 | 城西店  </title></head>
<body><h1>本周推荐</h1></body>
```

**自查输出**　短文本和真实网页分开核对。短文本只用于调试，最终脚本里无需保留。

```text
周末书单 | 城西店
```

```text
https://books.toscrape.com/catalogue/category/books/travel_2/index.html
Travel | Books to Scrape - Sandbox
```

**必做验收**

- [x] 用 `httpx.Client` 的 `get` 请求分类页，从响应的 `.text` 里提取两个标题标记之间的文字，保留竖线和后面的站名。
- [x] 运行 `uv run python sync_titles.py`，能看到第一组网址与完整标题。真实标题中间有换行，按文字内容核对，空白和排版可以不同。

<details><summary>不知道从哪里下手时，先试一个相机日志的例子</summary>

在 Python 里试试 `"设备=后摄".split("=")`。先看它分出了几段，再想一想，按标题的开始标记切开网页后，应在哪段里找结束标记？每做一次切分就检查一次结果，再往下写。

想把换行整理成单行，可以比较 `"夜景\n   模式".split()` 和 `" ".join(["夜景", "模式"])` 的结果。参见 Python 3.14 文档的 [split](https://docs.python.org/zh-cn/3.14/builtins/stdtypes.html#str.split) 和 [join](https://docs.python.org/zh-cn/3.14/builtins/stdtypes.html#str.join)。

</details>

**到这里正好约 60 分钟。** 下次直接接着改这个文件，单页试跑的部分可以并入循环。

### 第二步 · 给十个书签配标题（50 分钟）

题目使用 [Books to Scrape](https://books.toscrape.com/) 的十个静态分类页。下表的序号对应 [urls.txt](../project_web_titles/urls.txt) 的行号，直接使用清单即可。若按行读文件，留意行尾的换行符。

| 序号  | 网页                                                                                | 序号  | 网页                                                                              |
| --- | --------------------------------------------------------------------------------- | --- | ------------------------------------------------------------------------------- |
| 1   | [旅行](https://books.toscrape.com/catalogue/category/books/travel_2/index.html)     | 6   | [音乐](https://books.toscrape.com/catalogue/category/books/music_14/index.html)   |
| 2   | [推理](https://books.toscrape.com/catalogue/category/books/mystery_3/index.html)    | 7   | [奇幻](https://books.toscrape.com/catalogue/category/books/fantasy_19/index.html) |
| 3   | [经典](https://books.toscrape.com/catalogue/category/books/classics_6/index.html)   | 8   | [科学](https://books.toscrape.com/catalogue/category/books/science_22/index.html) |
| 4   | [哲学](https://books.toscrape.com/catalogue/category/books/philosophy_7/index.html) | 9   | [诗歌](https://books.toscrape.com/catalogue/category/books/poetry_23/index.html)  |
| 5   | [小说](https://books.toscrape.com/catalogue/category/books/fiction_10/index.html)   | 10  | [历史](https://books.toscrape.com/catalogue/category/books/history_32/index.html) |

**必做验收**

- [x] 在同一个 `with httpx.Client()` 代码块中，用一个同步客户端按清单顺序逐页请求。正式运行时每个地址请求一次，包括第一个书签。
- [x] 用字符串方法从各页实际返回的源码取标题。输出十组网址与标题，顺序与清单相同。可以逐组打印，也可以收集后统一打印。
- [x] 对照下方抽查第 1、6、10 组，再任选中间一组，打开对应网页核对浏览器标签页上的标题。

**示例输出节选**　只列三组用于定位，分隔方式自定。

```text
https://books.toscrape.com/catalogue/category/books/travel_2/index.html
Travel | Books to Scrape - Sandbox

https://books.toscrape.com/catalogue/category/books/music_14/index.html
Music | Books to Scrape - Sandbox

https://books.toscrape.com/catalogue/category/books/history_32/index.html
History | Books to Scrape - Sandbox
```

今天只处理这十页。遇到网络超时，先用浏览器打开同一地址，恢复后再试。无需编写重试逻辑或处理缺少标题的网页。

### 第三步 · 这十页一共等了多久？（30 分钟）

回看[你昨天写的逐个等待版](../day5/ex1_sequential.py)，找到两次读取时钟的位置。把同样的计时思路用到今天的整批请求上。[Python 3.14 官方文档 · perf_counter](https://docs.python.org/zh-cn/3.14/library/time.html#time.perf_counter)

**必做验收**

- [ ] 用 `time.perf_counter()` 计时。准备好网址和客户端后，在第一次请求前开始，提取完第十个标题后结束。输出整批耗时，单位为秒。
- [ ] 用 `uv run python sync_titles.py` 完整运行一次，把同一轮的十组结果和总耗时贴在下面，留给 W6D7 对照。

**末行示例**　数字只演示显示方式，按你的实测值记录，没有速度要求。

```text
同步获取 10 页共用 8.36 秒
```

**我的运行记录**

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
同步获取 10 页共用 3.3397499000420794 秒
```

## 三、今日小结（10 分钟，自己填）

1. 假设第一个请求要等 2 秒才收到响应，第二个请求最早什么时候能发出？结合你脚本里的某一行解释。

   **我的答案：**那至少要等两秒，因为要等一个请求响应并走到打印语句才能到第二个请求去。因为我的for循环是要一个一个执行的。

2. 换一台装好 Python 和 uv 的电脑，拿到项目但没有 `.venv`。运行脚本时，uv 从哪个文件知道要装 HTTPX，从哪个文件查到锁定版本，会把依赖安装到哪里？

   **我的答案：从pytproject.toml知道要装HTTPX，从uv.lock查到锁定版本，会把依赖安装到.venv里**
- 实际用时：90 分钟
- 今天学会了：无
- 还不太懂的：无
- 遇到的报错及原因：响应超时。

完成后用 `git status` 核对改动，保留项目配置和锁文件，`.venv` 留在本机。自己完成 `git add`、`git commit`、`git push`，再对我说 **「批改 W6D6」**。
