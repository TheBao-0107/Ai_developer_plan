vec = [-4, -2, 0, 2, 4]
#列表推导式中，for部分决定放进去什么，if决定保留哪几项
print(f"{[num for num in vec if num >= 0]}")

student_tuples = [
    ("john", "A", 15),
    ("jane", "B", 12),
    ("dave", "B", 10),
]

sorted_students_tuples = sorted(student_tuples, key=lambda pair: pair[2])
#`sorted` 的 `key` 函数每次接收一个元素。它从中取冒号后面的值来排序。
print(sorted_students_tuples)
