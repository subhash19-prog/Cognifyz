def convert_temperature():
    print("--- Temperature Converter ---")
    
    try:
        temp_input = float(input("Enter the temperature value: "))
        unit = input("Enter the unit (C for Celsius, F for Fahrenheit): ").strip().upper()
        if unit == 'C':
            converted_temp = (temp_input * 9/5) + 32
            print(f"\nResult: {temp_input}°C is equal to {converted_temp:.2f}°F")    
        elif unit == 'F':
            converted_temp = (temp_input - 32) * 5/9
            print(f"\nResult: {temp_input}°F is equal to {converted_temp:.2f}°C")    
        else:
            print("\nError: Invalid unit. Please enter 'C' or 'F'.")        
    except ValueError:
        print("\nError: Invalid input. Please enter a numerical value for the temperature.")
if __name__ == "__main__":
    convert_temperature()