from src import calculator

if __name__ == "__main__": 
    num = float(input("Enter a number: "))
    another_num = float(input("Enter anohter number: "))
    operation = input("Enter an operation (add, substract, multiply, divide): ")
    result = calculator.calculate(operation, num, other_num)
    print(result)
