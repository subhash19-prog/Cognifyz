import re

def is_palindrome(text: str) -> bool:
    """
    Checks if a string is a palindrome, ignoring case and non-alphanumeric characters.
    """
    cleaned_text = re.sub(r'[^a-zA-Z0-9]', '', text).lower()
    return cleaned_text == cleaned_text[::-1]
test_strings = [
    "racecar",                         
    "Taco cat",                        
    "A man, a plan, a canal: Panama!", 
    "hello world",                     
    "12321"                            
]
for phrase in test_strings:
    status = "Palindrome" if is_palindrome(phrase) else "Not a Palindrome"
    print(f"{phrase:35} -> {status}")