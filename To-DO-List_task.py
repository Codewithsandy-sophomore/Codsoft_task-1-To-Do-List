def calculator():
    print("Calculator")
    while True:
        try:
            num1 = float(input("Enter the first number: "))
            break
        except ValueError:
            print("Invalid input! Please enter a valid number.")
    while True:
        try:
            num2 = float(input("Enter the second number: "))
            break
        except ValueError:
            print("Invalid input! Please enter a valid number.")
    print("Choose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    while True:
        choice = input("Enter your choice (1/2/3/4): ")
        if choice == '1':
            result = num1 + num2
            operation = "Addition"
            break
        elif choice == '2':
            result = num1 - num2
            operation = "Subtraction"
            break
        elif choice == '3':
            result = num1 * num2
            operation = "Multiplication"
            break
        elif choice == '4':
            if num2 == 0:
                print("Error: Division by zero is not allowed. Please enter a different second number.")
                while True:
                    try:
                        num2 = float(input("Enter the second number: "))
                        if num2 != 0:
                            break
                    except ValueError:
                        print("Invalid input! Please enter a valid number.")
            result = num1 / num2
            operation = "Division"
            break
        else:
            print("Invalid choice! Please enter 1, 2, 3, or 4.")
    print(f"{operation} result of {num1} and {num2} is: {result}")
if __name__ == "__main__":
    calculator()
