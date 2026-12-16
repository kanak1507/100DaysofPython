import art
def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}
def calculator():
    print(art.logo)
    continue_loop = True
    num1 = float(input("What is the first number?: "))
    while continue_loop:
        for symbol in operations:
            print(symbol)
        operator = input("Pick an operation: ")
        num2 = float(input("What is the next number?: "))
        answer = operations[operator](num1, num2)
        print(f"{num1} {operator} {num2} = {answer}")
        choice = input(f"Type 'y' to continue calculating with {answer}, or type 'n' to start a new calculation: ")
        if choice == "y":
            num1 = answer
        else:
            continue_loop = False
            print("\n" * 20)
            calculator()
calculator()
