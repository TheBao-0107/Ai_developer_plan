# from ..trip_ledger.ex1_balance import func_balance as balance
from .ex1_balance import func_balance as balance

def statement(note: str, amount: int) -> None:
    print(f"{note} 待报销 {amount} 元")


if __name__ == "__main__":
    statement("杭州车费", balance([16, 9], 5))
    statement("会场打印", balance([8, 7], 12))
