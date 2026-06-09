import pytest
from calculator.calculator import do_math

def test_add_operation():
    assert do_math("+", 5, 5) == 10


def test_subtract_operation():
    assert do_math("-", 10, 5) == 5


def test_multiply_operation():
    assert do_math("*", 4, 5) == 20


def test_divide_operation():
    assert do_math("/", 20, 4) == 5


def test_invalid_operation():
    with pytest.raises(ValueError):
        do_math("%", 5, 5)