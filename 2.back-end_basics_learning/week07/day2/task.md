# W7D2 · 从交错的请求日志里找出一页的等待时间

> 计划日期 2026-12-15（周二）　｜　实际日期 2026-12-28（周一）　｜　Linux 工具练习 · 60 分钟
>
> **工作位置**　WSL2 的 Ubuntu 终端，练习目录 `~/w7d2-books`。命令和脱敏输出写在本页。
>
> **学习资料**　Ubuntu 手册 [grep](https://manpages.ubuntu.com/manpages/resolute/man1/grep.1.html) · [Bash](https://manpages.ubuntu.com/manpages/resolute/man1/bash.1.html) · [ps](https://manpages.ubuntu.com/manpages/resolute/man1/ps.1.html) · [chmod](https://manpages.ubuntu.com/manpages/resolute/man1/chmod.1.html)。只查下文用到的部分。

## 今日目标

- [x] 用管道和 `grep` 找全指定页面的两行日志，再回到原文找出等待期间发生的事。
- [x] 用 `ps` 认出自己刚启动的练习进程，用 `kill` 结束它，复查同一编号。
- [x] 用 `chmod` 改动并恢复练习副本的写权限，用 `export` 让新启动的命令读到示例值。

## 一、学习与准备（30 分钟）

### 1. 取一份熟悉的日志（5 分钟）

[requests.txt](requests.txt) 取自 [W6D7 导师复测的三页计时表](../../week06/day7/review.md)。我把每页的两个时刻拆成两行，按时间排列。第一列是从首次请求开始算起的秒数。今天直接读这六行，无需重新联网。

打开 Ubuntu，逐行运行。若同名目录已存在，换一个新名字。确认 `pwd` 显示新目录、`ls` 为空后再复制。

```bash
cd ~
mkdir w7d2-books
cd w7d2-books
pwd
ls
```

```bash
cp /mnt/d/Code/Ai_developer_plan/2.back-end_basics_learning/week07/day2/requests.txt requests.txt
cp requests.txt copy.txt
cat requests.txt
```

### 2. 用文件名看懂管道（10 分钟）

`|` 把左边命令的标准输出交给右边命令作为输入。`grep` 逐行检查输入，默认区分大小写，命中时保留整行。先猜每条命令能看到几个文件名，再手敲验证。

```bash
ls
ls | grep 'copy'
ls | grep 'draft'
```

第二条应只显示 `copy.txt`。第三条应直接回到提示符。再敲一次 `ls`，确认两个文件都还在。以后遇到空结果，可以单独运行管道左边的命令，先看它有没有输出。

### 3. 读懂进程清单（7 分钟）

程序运行起来就是进程。PID 是系统分配给它的编号。`ps` 拍下当前这一刻的进程清单，`-o` 让你选择想看的列。

```bash
ps -o pid,comm
ps -o pid,args
```

在第一份清单里找 `bash`，再用同一 PID 到第二份里找它。观察 `args` 一列如何显示启动命令和参数。今天用 `kill` 向指定 PID 发送终止请求，等练习 2 有了自己的目标再用。

### 4. 认出写权限和环境变量（8 分钟）

运行 `ls -l copy.txt`。最左边一串字符中，跳过表示文件类型的第一位，接下来三位依次是所有者的读、写、执行权限。例如 `-rw-r--r--` 中，所有者有 `r` 和 `w`，没有 `x`。用 `chmod` 时，`u` 代表所有者，`+` 增加权限，`-` 移除权限。

环境变量能把一个设置传给随后启动的程序。用虚构的书架名试一次，等号两边不留空格。

```bash
export W7D2_SHELF=blue
printenv W7D2_SHELF
```

**提前预习**　这里只用 [`printenv`](https://manpages.ubuntu.com/manpages/resolute/man1/printenv.1.html) 核对指定变量。看到 `blue` 即可。始终带上示例变量名，避免显示或粘贴其他环境变量。

## 二、操作与自查（25 分钟）

### 练习 1 · 复查 Mystery 的等待区间（10 分钟）

**先独立做**　前 7 分钟合上示例，从空白命令行开始。输入是 `requests.txt` 的内容，自己写一条带管道和 `grep` 的命令，只保留 Mystery 页的记录。卡住再查手册或要一个方向提示。

**验收**　用 `cat requests.txt` 对照原文。结果应恰好两行，先「开始」后「收到」，保留原时间和页名，没有其他页。剩下 3 分钟用原文回答下面的问题。

**我的命令和两行输出**

```text
bao@BaoComputer:~/w7d2-books$ cat requests.txt | grep Mystery
0.023 开始 Mystery
1.116 收到 Mystery
```

**针对 W6 周测的单线程并发**　Mystery 开始之后、收到响应之前，事件循环还调度了哪一页的请求，让它从开始走到收到响应？引用那一页的两个时刻，用一句话解释。只看筛选结果会漏掉什么？

**我的答案：**0.025 开始 Fiction 和 0.816 收到 Fiction，“会漏掉什么？”这个问题，我没听懂你想问什么，是想表达筛选结果不会连带上两个记录中的相关内容是吗？

### 练习 2 · 只结束自己的等待进程（8 分钟）

**提前预习**　[`sleep`](https://manpages.ubuntu.com/manpages/resolute/man1/sleep.1.html) 用来创建一个能自动退出的练习进程。例如 `sleep 2 &` 会在后台等待 2 秒，终端可以继续输入。下面用 300 秒留出核对时间。

1. 在同一个 Ubuntu 窗口运行 `sleep 300 &`。记下方括号**后面**的正整数 PID，方括号里的是作业号。
2. 运行 `ps -o pid,args`，找到这个 PID。**只有 PID 和启动命令 `sleep 300` 都吻合时**，才运行 `kill PID`，把 PID 换成刚核对的数字。找不到就停下，若已超时，重新启动并核对新 PID。
3. 等一秒，运行 `ps -p PID -o pid,args` 复查，同样换成刚才的数字。若只剩表头，说明该进程已不在清单中。

**我的记录**　贴启动时的编号、结束前的目标行、实际执行的命令和复查结果。其他进程不用贴。

```text
bao@BaoComputer:~/w7d2-books$ sleep 300 &
[1] 1311
bao@BaoComputer:~/w7d2-books$ ps -o pid,args
    PID COMMAND
    322 -bash
   1311 sleep 300
   1329 ps -o pid,args
bao@BaoComputer:~/w7d2-books$ kill 1311
[1]+  Terminated                 sleep 300
bao@BaoComputer:~/w7d2-books$ ps -p 1311 -o pid,args
    PID COMMAND
bao@BaoComputer:~/w7d2-books$ ps
    PID TTY          TIME CMD
    322 pts/0    00:00:00 bash
   1366 pts/0    00:00:00 ps
```

### 练习 3 · 保护日志副本，切换示例值（7 分钟）

只在 Ubuntu 练习目录里操作。逐行运行，比较三次输出中所有者的写权限。

```bash
ls -l copy.txt
chmod u-w copy.txt
ls -l copy.txt
chmod u+w copy.txt
ls -l copy.txt
```

再用 `export` 把当前窗口的 `W7D2_SHELF` 改成 `green`，运行 `printenv W7D2_SHELF` 核对。

**验收**　所有者的 `w` 应先消失再恢复，最后一次查询应显示 `green`。只贴三段权限字符和更改、查询变量的命令及结果。

```text
bao@BaoComputer:~/w7d2-books$ ls -l copy.txt
-rwxr-xr-x 1 bao bao 124 Dec 28 23:11 copy.txt
bao@BaoComputer:~/w7d2-books$ chmod u-w copy.txt
bao@BaoComputer:~/w7d2-books$ ls -l copy.txt
-r-xr-xr-x 1 bao bao 124 Dec 28 23:11 copy.txt
bao@BaoComputer:~/w7d2-books$ chmod u+w copy.txt
bao@BaoComputer:~/w7d2-books$ ls -l copy.txt
-rwxr-xr-x 1 bao bao 124 Dec 28 23:11 copy.txt
bao@BaoComputer:~/w7d2-books$ export W7D2_SHELF=green
bao@BaoComputer:~/w7d2-books$ printenv W7D2_SHELF
green
```

## 三、今日小结（5 分钟，我自己填）

- 实际用时　20  分钟
- 筛选日志时，我独立做到了哪一步？之后查了什么或用了什么提示？全部由我独立完成，没有用任何提示
- 如果有偏差，第一处在哪里？用原输入复测后怎样？无32

检查记录并隐去用户名等个人信息。完成后告诉导师「批改 W7D2」。若时间用完，标明停在哪一步，下次从这里继续。
