from models import Ledger
from pathlib import Path
import json


class Choose:
    add = "1"
    delete = "2"
    view_all = "3"
    view_date_summary = "4"
    quit = "5"

    def delete_record():
        """删一笔账单"""
        path = Path("ledger.json")
        ledger = Ledger()
        # 首次打开程序就删账
        if not path.exists():
            print("您当前本地还没有账单可供删除！")
            return False
        # 非首次删账
        else:
            ledger = Ledger(json.loads(path.read_text(encoding="utf-8")))
        try:
            note = input("请输入您要删除的这笔帐的备注\n")
            if not ledger.delete_record(note):
                print("找不到这笔账")
                return False
            else:
                print(f"已删除：{note}")
                Path("ledger.json").write_text(
                    json.dumps(ledger.list_all(), ensure_ascii=False), encoding="utf-8"
                )
                return True
        except ValueError:
            print("输入异常，请重新输入")
            return True
        except IndexError:
            print("输入的编号错误，请重新输入")
            return True

    def add_record():
        try:
            """记一笔账单"""
            path = Path("ledger.json")
            ledger = Ledger()
            # 首次打开程序就记账
            if not path.exists():
                print("欢迎您首次使用记账本，请记录您的账单吧！")
            # 非首次记账
            else:
                ledger = Ledger(json.loads(path.read_text(encoding="utf-8")))
            date = input("请输入日期\n")
            category = input("请输入类别\n")
            amount = int(input("请输入正整数金额\n"))
            if amount <= 0:
                return False
            note = input("请输入备注\n")
            ledger.add_record(
                {"date": date, "category": category, "amount": amount, "note": note}
            )
            Path("ledger.json").write_text(
                json.dumps(ledger.list_all(), ensure_ascii=False), encoding="utf-8"
            )
            return True
        except json.decoder.JSONDecodeError:
            print("您的ledger.json文件格式异常，请检查后重试")
            return True
        except ValueError:
            print("输入异常，请重新输入")
            return True

    def view_all_record():
        """查看全部明细"""
        path = Path("ledger.json")
        # 首次打开程序就查看明细，应告诉用户当前有0笔，随后可以记一笔
        if not path.exists():
            print("欢迎您首次使用记账本，当前为0笔账，请先记一笔帐后再查看吧！")
        else:
            # 查看全部明细
            print(f"请查看所有明细↓↓↓")
            ledger = Ledger(json.loads(Path("ledger.json").read_text(encoding="utf-8")))
            for record in ledger.list_all():
                print(
                    f"{record['date']} | {record['category']} | {record['amount']} 元 | {record['note']}"
                )

    def view_summary():
        """查看当月总支出"""
        path = Path("ledger.json")
        if not path.exists():
            print("欢迎您首次使用记账本，当前为0笔账，请先记一笔帐后再查看吧！")
        else:
            date = input("请输入您要查询的年和月\n")
            ledger = Ledger(json.loads(path.read_text(encoding="utf-8")))
            print(f"{date} 合计 {ledger.summary_of_month(date)} 元")


if __name__ == "__main__":
    while True:
        try:
            user_input = input(
                "请选择：\n 1.记一笔账 2.删一笔账 3.查看全部明细 4.查看月合计支出 5.退出程序\n"
            )
            if user_input == Choose.add:
                # 记一笔账单
                if not Choose.add_record():
                    print("只可以记录正整数金额哦")
                    continue
            elif user_input == Choose.delete:
                Choose.delete_record()
            elif user_input == Choose.view_all:
                Choose.view_all_record()
            elif user_input == Choose.view_date_summary:
                Choose.view_summary()
            elif user_input == Choose.quit:
                if Path("ledger.json").exists():
                    json.loads(Path("ledger.json").read_text(encoding="utf-8"))
                print("账单已保存，再见！")
                break
            else:
                print("无效输入")
        except json.decoder.JSONDecodeError:
            print("您的ledger.json文件格式异常，请检查后重试")
            break
