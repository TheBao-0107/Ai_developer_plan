# W7D1 · 在 WSL2 的 Ubuntu 里整理书签清单

> 计划日期 2026-12-14（周一）　｜　实际日期 2026-12-27（周日）　｜　预计用时 60 分钟
>
> **学习资料**　[微软 · 安装 WSL](https://learn.microsoft.com/zh-cn/windows/wsl/install) · [Ubuntu · Linux 命令行入门](https://ubuntu.com/os/docs/latest/tutorial/learn-the-command-line/the-linux-command-line-for-beginners/)

上周你用 [urls.txt](../../week06/project_web_titles/urls.txt) 抓取了 10 个网页的标题。今天要在 Ubuntu 里核对这份清单。D 盘原件留在上周的项目里，所有改名和删除操作都在 Linux 练习目录里做。

## 今日目标

- [x] 在 Windows PowerShell 里查出 Ubuntu 使用的 WSL 版本，能进入 Ubuntu。
- [x] 在 Ubuntu 里用 `pwd` 确认位置，用 `ls` 跟踪文件名的变化，最后只删掉自己创建的临时副本。

今天只练命令。把实际敲过的命令和关键输出贴在本页，用户名可以打码。

## 一、学习与准备（约 30 分钟）

### 1. PowerShell · 确认 Ubuntu 用的是 WSL2（约 15 分钟）

WSL 让你在 Windows 上运行 Linux。Ubuntu 是今天要用的 Linux 发行版。先在 **Windows PowerShell** 里手敲这条命令，小写字母 `l` 表示列出发行版。

```powershell
wsl -l -v
```

| 你看到的情况                      | 下一步                                                                                     |
| --------------------------- | --------------------------------------------------------------------------------------- |
| Ubuntu 那一行的 `VERSION` 是 `2` | 跳过安装。即使状态是 `Stopped`，也可以从开始菜单打开对应的 Ubuntu。                                              |
| 系统提示尚未安装 WSL                | 以管理员身份打开 PowerShell，运行 `wsl --install`。按提示重启电脑，再从开始菜单打开 Ubuntu。                         |
| 已有 WSL，但列表中没有 Ubuntu        | 在 PowerShell 运行 `wsl --install -d Ubuntu`，按提示完成安装并打开 Ubuntu。                            |
| Ubuntu 的 `VERSION` 是 `1`    | 先备份已有的重要文件，再看[微软的版本转换说明](https://learn.microsoft.com/zh-cn/windows/wsl/basic-commands)。 |

首次打开 Ubuntu 时，按提示创建 Linux 用户名和密码。输入密码时屏幕不会显示字符，密码只留在本机。[首次设置说明](https://learn.microsoft.com/zh-cn/windows/wsl/setup/environment)

**验收**　在 PowerShell 再运行一次 `wsl -l -v`，确认 Ubuntu 行末的版本为 `2`。保留 Ubuntu 窗口，下一步在那里操作。

**我的 PowerShell 记录**（贴命令、表头和 Ubuntu 那一行）

```text
PS C:\WINDOWS\system32> wsl -l -v
  NAME      STATE           VERSION
* Ubuntu    Running         22
```

如果下载或重启占满了准备时间，先记下停在哪一步。有报错就贴最后一行，等环境就绪后再继续。

### 2. Ubuntu · 把上周的清单带进练习目录（约 15 分钟）

从这里开始，**切到 Ubuntu 窗口**。先看 Ubuntu 教程里的「Relative and absolute paths」和「Moving and manipulating files」，只读下面要用的命令。

| 你想知道什么     | 可以怎么做                                             |
| ---------- | ------------------------------------------------- |
| 我在哪？这里有什么？ | `pwd` 打印当前目录的完整路径，`ls` 列出目录内容。                    |
| 怎么去另一个目录？  | `cd` 切换目录。`~` 代表自己的主目录，`..` 代表上一级目录。`mkdir` 创建目录。 |
| 怎么指定文件？    | 以 `/` 开头的路径从根目录出发。只写文件名时，从当前目录找。                  |

逐行手敲。先回自己的主目录，再新建一个空目录。若提示同名目录已存在，就换一个没用过的名字，后面也用新名字。

```bash
cd ~
mkdir w7d1-books
cd w7d1-books
pwd
ls
```

确认 `pwd` 显示刚建的目录，`ls` 没列出文件，再执行下面三行。WSL 默认通过 `/mnt/d/` 访问 [Windows 的 D 盘](https://learn.microsoft.com/zh-cn/windows/wsl/filesystems)。第一行可以复制，长路径是来源，最后的 `urls.txt` 是放在当前目录里的文件名。

```bash
cp /mnt/d/Code/Ai_developer_plan/2.back-end_basics_learning/week06/project_web_titles/urls.txt urls.txt
ls
less urls.txt
```

在 `less` 里用方向键浏览，记住首尾两条网址的分类，按 `q` 退出。接下来把这份 `urls.txt` 当作对照文件，保留它。

**小提醒**　`cp`、`mv`、`rm` 成功时通常没有输出。每步之后用 `ls` 验证，看到报错就先停下来检查路径。

## 二、练习（约 25 分钟）

### 练习 1（基础，约 10 分钟）· 给核对用的副本改名

留在刚才的 Ubuntu 练习目录。参考 `cp 来源 目标` 和 `mv 旧名 新名`，自己写出两条操作命令。每做一步就运行一次 `ls`，观察原来的文件名还在不在。

**必做验收**

- [x] 先运行 `pwd`，确认当前目录。用 `cp` 把 `urls.txt` 复制为 `draft.txt`。
- [x] 用 `mv` 把刚建的副本改名为 `checked.txt`，保留 `urls.txt`。

**自查示例**（只核对文件名，顺序和空格不限）

```text
复制后    draft.txt    urls.txt
改名后    checked.txt  urls.txt
```

**我的 Ubuntu 记录**（贴 `pwd`、两条操作命令和每次 `ls` 的结果）

```text
bao@BaoComputer:~/w7d1-books$ pwd
/home/bao/w7d1-books
bao@BaoComputer:~/w7d1-books$ cp urls.txt draft.txt
bao@BaoComputer:~/w7d1-books$ ls
draft.txt  urls.txt
bao@BaoComputer:~/w7d1-books$ mv draft.txt checked.txt
bao@BaoComputer:~/w7d1-books$ ls
checked.txt  urls.txt
```

### 练习 2（基础，约 10 分钟）· 核对首尾，清理临时副本

用 `cat 文件名` 把改名后的清单打印到终端，对照刚才在 `less` 里看到的首尾两条网址。然后逐行运行下面两条命令，确认自己正在哪个目录、准备删哪个文件。

```bash
pwd
ls
```

**必做验收**

- [x] 用 `cat` 查看 `checked.txt`，首尾两条网址都与对照文件一致。
- [x] 确认位置和文件名后，用 `rm 文件名` **只删除 `checked.txt`**。`rm` 删除的文件不会进入回收站，手敲这一个文件名即可。再运行 `ls`，确认对照文件仍在。

**自查示例**（清理后在练习目录运行 `ls`）

```text
urls.txt
```

**我的 Ubuntu 记录**（贴命令、`cat` 的首尾两行、删除前的路径和前后两次目录清单）

```text
bao@BaoComputer:~/w7d1-books$ ls
checked.txt  urls.txt
bao@BaoComputer:~/w7d1-books$ cat checked.txt
https://books.toscrape.com/catalogue/category/books/travel_2/index.html
https://books.toscrape.com/catalogue/category/books/mystery_3/index.html
https://books.toscrape.com/catalogue/category/books/classics_6/index.html
https://books.toscrape.com/catalogue/category/books/philosophy_7/index.html
https://books.toscrape.com/catalogue/category/books/fiction_10/index.html
https://books.toscrape.com/catalogue/category/books/music_14/index.html
https://books.toscrape.com/catalogue/category/books/fantasy_19/index.html
https://books.toscrape.com/catalogue/category/books/science_22/index.html
https://books.toscrape.com/catalogue/category/books/poetry_23/index.html
https://books.toscrape.com/catalogue/category/books/history_32/index.html
bao@BaoComputer:~/w7d1-books$ rm -rf checked.txt
bao@BaoComputer:~/w7d1-books$ ls
urls.txtBaoComputer:~$
```

### 练习 3（看命令说结果，约 5 分钟）· 换个目录还能读到吗？

假设你刚做完练习 2，当前目录只有 `urls.txt`。下面四行连续执行。只做预测，无需实际创建目录。

```bash
mkdir archive
cp urls.txt archive/recheck.txt
cd archive
ls
```

最后的 `ls` 会列出哪些文件名？如果紧接着输入 `cat urls.txt`，能看到那 10 条网址吗？用一句话说清它会去哪里找。

**我的答案：**

> 会列出一个recheck.txt，不能，因为此时已经到archive目录下的，当前目录下面没有urls.txt这个文件，它会在当前目录中找，也就是./urls.txt

**可选挑战**　接着上面的场景，保持当前目录不变。怎样用一条 `cat` 命令读到上一级的 `urls.txt`？只写命令即可。

**我的答案：**

> cat ../urls.txt

## 三、今日小结（5 分钟，我自己填）

- 实际用时 5 分钟
- 今天学会了：这些本来就很熟练了
- 还不太懂的：无
- 遇到的报错（贴最后一行）及原因：无

完成后，回到 Windows 仓库用 `git status` 核对改动，自己完成 `git add`、`git commit` 和 `git push`，再告诉我 **「批改 W7D1」**。
