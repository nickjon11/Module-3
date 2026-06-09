def add(num1, num2):
    return num1 + num2
def subtrac(num1, num2):
    return num1 - num2
def multiply(num1, num2):
    return num1 * num2
def divide(num1, num2):
    if num2 == 0:
        raise ZeroDivisionError("You can't divide by zero.")
    return num1 / num2
