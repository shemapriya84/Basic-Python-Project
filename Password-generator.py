# Password Generator

import secrets
import string

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

if length < 4:
    print("Password length must be at least 4.")

else:

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ""

    # Ensure all character categories are included
    password += secrets.choice(string.ascii_lowercase)
    password += secrets.choice(string.ascii_uppercase)
    password += secrets.choice(string.digits)
    password += secrets.choice(string.punctuation)

    # Generate remaining characters
    for i in range(length - 4):
        password += secrets.choice(characters)

    # Shuffle password characters securely
    password = ''.join(secrets.SystemRandom().sample(password, len(password)))

    print("Generated Password:", password)