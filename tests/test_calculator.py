import pytest

from calculator import add, divide


def test_add():
    assert add(2, 3) == 5


def test_add_negative_numbers():
    assert add(-2, -3) == -5


def test_divide():
    assert divide(10, 2) == 5


def test_divide_decimal():
    assert divide(5, 2) == 2.5


def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)


def test_add_floats():
    assert add(1.5, 2.5) == 4.0


def test_add_floats():
    assert add(1.5, 2.5) == 4.0
