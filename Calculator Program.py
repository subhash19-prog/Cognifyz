def calculator():
    print("--- Basic Calculator ---")
    try:
        num1 = float(input("Enter the first number: "))
        operator = input("Enter an operator (+, -, *, /, %): ").strip()
        num2 = float(input("Enter the second number: "))
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                print("\nError: Cannot divide by zero.")
                return
            result = num1 / num2
        elif operator == '%':
            if num2 == 0:
                print("\nError: Cannot find modulo by zero.")
                return
            result = num1 % num2
        else:
            print("\nError: Invalid operator. Please use +, -, *, /, or %.")
            return
        print(f"\nResult: {num1} {operator} {num2} = {result}")
        
    except ValueError:
        print("\nError: Invalid input. Please enter numeric values for the numbers.")
if __name__ == "__main__":
    calculator()