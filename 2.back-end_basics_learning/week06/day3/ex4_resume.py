# 可选挑战 · 暂停检查，再继续统计
# 在下面写你的代码
def slow_frame(time_list: list[int]):
    for time in time_list:
        print(f"检查 {time}")
        if time > 33:
            yield time


test = slow_frame([18, 33, 41, 26, 41, 52])
count: int = 0
first_slow_frame = next(test)
count += 1
print(f"首个慢帧 {first_slow_frame} 毫秒，超出 {first_slow_frame - 33} 毫秒")

print("继续检查")
for slow_frame in test:
    print(f"后续慢帧 {slow_frame} 毫秒")
    count += 1
print(f"共 {count} 个慢帧")
