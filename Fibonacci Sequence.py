def generate_fibonacci(n: int) -> list[int]:
    """
    Generates a Fibonacci sequence up to 'n' terms.
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]

    sequence = [0, 1]
    for _ in range(2, n):
        next_number = sequence[-1] + sequence[-2]
        sequence.append(next_number)
        
    return sequence

def main():
    print("--- Fibonacci Sequence Generator ---")
    
    try:
        terms = int(input("Enter the number of terms to generate: "))        
        if terms <= 0:
            print("Please enter a positive integer greater than zero.")
        else:
            fib_sequence = generate_fibonacci(terms)
            print(f"\nFibonacci sequence ({terms} terms):")
            print(", ".join(map(str, fib_sequence)))
            
    except ValueError:
        print("\nError: Invalid input. Please enter a valid whole number.")
if __name__ == "__main__":
    main()