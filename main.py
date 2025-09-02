from src import calculator

if __name__ == "__main__":
    num = float(input("Enter a number: "))
    another_num = float(input("Enter anohter number: "))
    operation = input("Enter an operation (+, -, *, /): ")
    result = calculator.calculate(operation, num, another_num)
    print(result)
