import math
import os

history = []

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero!"
    return x / y

def power(x, y):
    return x ** y

def remainder(x, y):
    return x % y

def sqrt(x):
    if x < 0:
        return "Error: Cannot calculate square root of negative number!"
    return math.sqrt(x)

def show_history():
    if not history:
        print("No calculations yet.")
    else:
        print("\n--- Calculation History ---")
        for entry in history:
            print(entry)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def calculator():
    while True:
        print("\n==== CLI Calculator ====")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power (x^y)")
        print("6. Remainder (x % y)")
        print("7. Square Root")
        print("8. Show History")
        print("9. Clear Screen")
        print("0. Exit")

        choice = input("Enter choice (0-9): ")

        if choice == '0':
            print("Goodbye!")
            break

        elif choice == '8':
            show_history()
            continue

        elif choice == '9':
            clear_screen()
            continue

        elif choice == '7':
            try:
                num = float(input("Enter number: "))
                result = sqrt(num)
                print("Result:", result)
                history.append(f"√{num} = {result}")
            except ValueError:
                print("Invalid input.")
            continue

        elif choice in ('1', '2', '3', '4', '5', '6'):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input! Please enter numbers.")
                continue

            if choice == '1':
                result = add(num1, num2)
                op = '+'
            elif choice == '2':
                result = subtract(num1, num2)
                op = '-'
            elif choice == '3':
                result = multiply(num1, num2)
                op = '*'
            elif choice == '4':
                result = divide(num1, num2)
                op = '/'
            elif choice == '5':
                result = power(num1, num2)
                op = '^'
            elif choice == '6':
                result = remainder(num1, num2)
                op = '%'

            print("Result:", result)
            history.append(f"{num1} {op} {num2} = {result}")

        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    calculator()
