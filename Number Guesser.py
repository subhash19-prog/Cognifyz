import random

def custom_guessing_game():
    print("--- Custom Number Guessing Game ---")
    while True:
        try:
            lower_bound = int(input("Enter the lowest possible number: "))
            upper_bound = int(input("Enter the highest possible number: "))
            
            if lower_bound >= upper_bound:
                print("Error: The highest number must be greater than the lowest number. Try again.\n")
                continue
            break
            
        except ValueError:
            print("Error: Invalid input. Please enter whole numbers.\n")
    target_number = random.randint(lower_bound, upper_bound)
    attempts = 0
    
    print(f"\nAwesome! I have chosen a number between {lower_bound} and {upper_bound}.")
    while True:
        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1            
            if guess < target_number:
                print("Too low! Try a higher number.")
            elif guess > target_number:
                print("Too high! Try a lower number.")
            else:
                print(f"\n🎉 Spot on! You guessed the number {target_number} correctly.")
                print(f"It took you {attempts} attempts to crack it.")
                break                 
        except ValueError:
            print("Invalid input. Please enter a valid whole number.")
if __name__ == "__main__":
    custom_guessing_game()