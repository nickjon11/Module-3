from calculator.MathCalc import add, subtrac, multiply, divide

operations = {
    "+": add,
    "-": subtrac,
    "*": multiply,
    "/": divide
}

def do_math(op, first_num, second_num):
    if op not in operations:
        raise ValueError("Not a valid operation")

    return operations[op](first_num, second_num)

def main():
    print("Simple Calculator V2 Model")

    operations_map = {
        "1": "+",
        "2": "-",
        "3": "*",
        "4": "/"
    }

    while True:
        print("\nSelect operation:")
        print("1 = Add")
        print("2 = Subtract")
        print("3 = Multiply")
        print("4 = Divide")
        print("q = Quit")

        choice = input("Enter choice: ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            return

        operations_map = {
            "1": "+",
            "2": "-",
            "3": "*",
            "4": "/"
        }

        if choice not in operations_map:
            print("Invalid choice. Try 1-4 or q.")
            # continue
            return

        op = operations_map[choice]

        try:
            a = float(input("First number: "))
            b = float(input("Second number: "))

            result = do_math(op, a, b)
            print("Result:", result)


        except ValueError as e:
            print("Error:", e)
        except ZeroDivisionError as e:
            print("Cannot divide by zero:", e)
        return
if __name__ == "__main__":
    main()

