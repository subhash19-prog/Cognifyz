import random

def guessing_game():
    print("--- Number Guessing Game ---")
    print("I have chosen a number between 1 and 100.")
    target_number = random.randint(1, 100)
    attempts = 0
    while True:
        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1
            if guess < target_number:
                print("Too low! Try again.")
            elif guess > target_number:
                print("Too high! Try again.")
            else:
                print(f"\n🎉 Congratulations! You guessed the number {target_number} correctly.")
                print(f"It took you {attempts} attempts.")
                break                 
        except ValueError:
            print("Invalid input. Please enter a whole number.")
if __name__ == "__main__":
    guessing_game()