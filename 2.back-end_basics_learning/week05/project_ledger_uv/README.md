# 命令行记账本 v3
## 功能
### 这个程序用来做什么？有哪些功能？
这是一个账单程序，用户可创建自己的账单，并记账或删账，同时支持用户查看全部账单明细或月合计支出。
### 退出后，账目保存在哪里？
账单会以ledger.json的名称和格式保存于用户执行程序时所在的目录下
### 拓展和优化
如果您是开发者，您可以关注models.py文件，来为账本类型拓展新的方法或优化现有的方法。
## 运行
从仓库的根目录进入到project_ledger_uv目录下后：
1：使用uv run python ledger.py去启动程序，你会读写project_ledger_uv下的ledger.json文件
2：使用uv run pytest -q test_ledger.py命令去测试程序，你会读写project_ledger_uv下的test_data.json文件