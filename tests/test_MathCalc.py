import pytest
from calculator.MathCalc import divide

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(3,0)

def do_math(operation, first_num, second_num):
    operation = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: a / b,
    }
    if operation not in operations:
        raise ValueError("Not a valid operation")
    
    return operations[operation](first_num, second_num)