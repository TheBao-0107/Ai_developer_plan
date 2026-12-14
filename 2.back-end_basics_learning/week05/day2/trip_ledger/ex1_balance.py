# 练习 1 · 算出一张差旅单待报销的金额。
# 在下面写你的代码
def func_balance(advance: list[int], reimbursement: int) -> int:
    """接收一组垫付金额和一个已报销金额，返回待报销金额"""
    return sum(advance) - reimbursement


if __name__ == "__main__":
    print(func_balance([18, 12], 8))
    print(func_balance([15], 15))
