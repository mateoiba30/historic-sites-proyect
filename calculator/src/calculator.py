from .add import add
from .substract import substract
from .multiply import multiply
from .division import dividir

def calculate(operation,a,b):
    if operation == "+":
        return add(a,b)
    elif operation == "-":
        return substract(a,b)
    elif operation == "*":
        return multiply(a,b)
    elif operation == "/":
        return dividir(a,b)
    else:
        return "Invalid operation"
