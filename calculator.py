def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2

calculator = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def main():
    should_continue = True

    n1 = int(input("Enter first number: "))

    while should_continue:

        for symbol in calculator:
            print(symbol)
        select_symbol=input("Enter choice: ")

        n2 = int(input("Enter second number: "))

        answer = (calculator[select_symbol](n1, n2))
        print(f"{n1} {select_symbol} {n2} = {answer}")

        choice=input(f"Type 'y' if you would like to continue with this {answer}, or type 'n' if you want to start over: ").lower()
        if choice == 'y':
            n1=answer
        else:
            should_continue=False
            print("BYE BYE")
            main()

main()

