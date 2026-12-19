from models import Ledger, Record
from pathlib import Path
import json


class Choose:
    add = "1"
    delete = "2"
    view_all = "3"
    view_date_summary = "4"
    quit = "5"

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
                ledger = Ledger(
                    [
                        Record(
                            record["date"],
                            record["category"],
                            record["note"],
                            record["amount"],
                        )
                        for record in json.loads(path.read_text(encoding="utf-8"))
                    ]
                )
            date = input("请输入日期\n")
            category = input("请输入类别\n")
            amount = int(input("请输入正整数金额\n"))
            if amount <= 0:
                print("您输入的金额不是正整数哦，请重新输入")
                return
            note = input("请输入备注\n")
            ledger.add_record(Record(date, category, note, amount))
            Path("ledger.json").write_text(
                json.dumps(
                    [
                        {
                            "date": record.date,
                            "category": record.category,
                            "amount": record.amount,
                            "note": record.note,
                        }
                        for record in ledger.list_all()
                    ],
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            return
        except json.decoder.JSONDecodeError:
            print("您的ledger.json文件格式异常，请检查后重试")
            return
        except ValueError:
            print("输入异常，请重新输入")
            return

    def view_all_record():
        """查看全部明细"""
        path = Path("ledger.json")
        # 首次打开程序就查看明细，应告诉用户当前有0笔，随后可以记一笔
        if not path.exists():
            print("欢迎您首次使用记账本，当前为0笔账，请先记一笔帐后再查看吧！")
        else:
            # 查看全部明细
            try:
                ledger = Ledger(
                    [
                        Record(
                            record["date"],
                            record["category"],
                            record["note"],
                            record["amount"],
                        )
                        for record in json.loads(
                            Path("ledger.json").read_text(encoding="utf-8")
                        )
                    ]
                )
                print(f"请查看所有明细↓↓↓")
                for record in ledger.list_all():
                    print(
                        f"{record.date} | {record.category} | {record.amount} 元 | {record.note}"
                    )
            except json.decoder.JSONDecodeError:
                print("您的ledger.json文件格式异常，请检查后重试")

    def view_summary():
        """查看月合计支出"""
        path = Path("ledger.json")
        # 首次打开程序就查看月合计支出，应告诉用户当前有0笔，随后可以记一笔
        if not path.exists():
            print("欢迎您首次使用记账本，当前为0笔账，请先记一笔帐后再查看吧！")
        else:
            try:
                date = input("请输入您要查看的年月：\n")
                ledger = Ledger(
                    [
                        Record(
                            record["date"],
                            record["category"],
                            record["note"],
                            record["amount"],
                        )
                        for record in json.loads(path.read_text(encoding="utf-8"))
                    ]
                )
                print(f"{date} 合计 {ledger.view_summary(date)} 元")
            except json.decoder.JSONDecodeError:
                print("您的ledger.json文件格式异常，请检查后重试")

    def delete_record():
        try:
            """删除一笔账"""
            path = Path("ledger.json")
            ledger = Ledger()
            # 首次打开程序就删账
            if not path.exists():
                print("欢迎您首次使用记账本，当前没有可供删除的账单哦")
            # 非首次删账
            else:
                ledger = Ledger(
                    [
                        Record(
                            record["date"],
                            record["category"],
                            record["note"],
                            record["amount"],
                        )
                        for record in json.loads(path.read_text(encoding="utf-8"))
                    ]
                )
            note = input("请输入您要删除的账单的备注\n")
            ledger.delete_record(note)
            Path("ledger.json").write_text(
                json.dumps(
                    [
                        {
                            "date": record.date,
                            "category": record.category,
                            "amount": record.amount,
                            "note": record.note,
                        }
                        for record in ledger.list_all()
                    ],
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            return
        except json.decoder.JSONDecodeError:
            print("您的ledger.json文件格式异常，请检查后重试")
            return
        except ValueError:
            print("输入异常，请重新输入")
            return


if __name__ == "__main__":
    while True:
        user_input = input(
            "请选择：\n 1.记一笔账 2.删一笔账 3.查看全部明细 4.查看月合计支出 5.退出程序\n"
        )
        if user_input == Choose.add:
            Choose.add_record()
        elif user_input == Choose.delete:
            Choose.delete_record()
        elif user_input == Choose.view_all:
            Choose.view_all_record()
        elif user_input == Choose.view_date_summary:
            Choose.view_summary()
        elif user_input == Choose.quit:
            print("再见！")
            break
        else:
            print("无效输入")
