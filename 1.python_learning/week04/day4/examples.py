class Employee:
    """雇员类（用于测试）"""

    def __init__(self, name, last_name, salary):
        self.name = name
        self.last_name = name
        self.salary = salary

    def give_raise(self, money=5000):
        """增加年薪"""
        self.salary += money