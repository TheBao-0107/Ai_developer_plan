# 练习 2 · 找到首个慢帧就停
# 在下面写你的代码
def slow_frame(time_list: list[int]):
    for time in time_list:
        print(f"检查 {time}")
        if time > 33:
            yield time


test = slow_frame([18, 33, 41, 26, 52])
first_slow_frame = next(test)
print(f"首个慢帧 {first_slow_frame} 毫秒，超出 {first_slow_frame - 33} 毫秒")
