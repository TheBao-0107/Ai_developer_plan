from examples import Employee
import pytest


def test_give_default_raise():
    employee = Employee("James", "Lebron", 100000)
    employee.give_raise()
    assert employee.salary == 105000


def test_give_custom_raise():
    employee = Employee("Harden", "James", 100000)
    employee.give_raise(10000)
    assert employee.salary == 110000


@pytest.fixture
def employee():
    """一个可供所有测试使用的employee实例"""
    return Employee("Bryant", "Kobe", 100000)


def test_give_default_raise_fixture(employee):
    employee.give_raise()
    assert employee.salary == 105000


def test_give_custom_raise_fixture(employee):
    employee.give_raise(10000)
    assert employee.salary == 110000
