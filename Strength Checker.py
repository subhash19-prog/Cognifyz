import string

def check_password_strength(password: str) -> dict:
    """
    Evaluates a password based on length, case, numbers, and special characters.
    Returns a dictionary containing the strength rating, score, and feedback.
    """
    score = 0
    feedback = []
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Make it at least 8 characters long.")
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Add at least one number.")
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        feedback.append("Add at least one special character (e.g., !@#$%).")
    if score == 5:
        strength = "Very Strong"
    elif score == 4:
        strength = "Strong"
    elif score == 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    return {
        "strength": strength,
        "score": f"{score}/5",
        "feedback": feedback
    }
if __name__ == "__main__":
    print("--- Password Strength Checker ---")
    user_password = input("Enter a password to test: ")
    
    result = check_password_strength(user_password)
    
    print(f"\nStrength: {result['strength']} ({result['score']})")
    if result['feedback']:
        print("To improve your password:")
        for tip in result['feedback']:
            print(f" - {tip}")