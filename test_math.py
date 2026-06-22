import pytest
from buggy_math import add, multiply, divide


def test_add_positive_numbers():
    assert add(2, 3) == 5  # FAILS: returns -1


def test_add_negative_numbers():
    assert add(-1, -2) == -3  # FAILS: returns 1


def test_multiply():
    assert multiply(3, 4) == 12


def test_divide():
    assert divide(10, 2) == 5.0


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)
