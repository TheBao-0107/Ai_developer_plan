import time


def make_label(window):
    def label(number):
        return f"{window}-{number}"

    return label


ticket = make_label("购票")
pre_time = time.perf_counter()
str_print = ticket(7)
print(f"耗时共：{time.perf_counter() - pre_time}秒")
print(str_print)
