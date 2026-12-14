# 可选挑战 · 从包外汇总两张差旅单待报销的金额。
# 在下面写你的代码
from trip_ledger.ex1_balance import func_balance as balance

if __name__ == "__main__":
    print(f"合计待报销 {balance([16, 9], 5) + balance([8, 7], 12)} 元")
