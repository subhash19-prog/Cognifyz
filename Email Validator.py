import re

def is_valid_email(email: str) -> bool:
    """
    Validates an email address format using regular expressions.
    """
    # Define the regex pattern for a standard email address
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    
    # Use re.match to check if the email fits the pattern
    if re.match(pattern, email):
        return True
    else:
        return False

test_emails = [
    "user@example.com",      
    "firstname.lastname@domain.co.in", 
    "invalid-email",          
    "user@.com",              
    "@example.com",           
    "user@domain"             
]

for email in test_emails:
    status = "Valid" if is_valid_email(email) else "Invalid"
    print(f"{email:35} -> {status}")