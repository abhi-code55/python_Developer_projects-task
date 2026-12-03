import random
import string

def generate_password(length):
    # Characters to use in the password
    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    # Generate password
    password = ""
    for _ in range(length):
        password += random.choice(characters)
    return password

print("===== Password Generator =====")

try:
    length = int(input("Enter password length: "))
    if length < 4:
        print("Password length should be at least 4 characters.")
    else:
        password = generate_password(length)
        print("\nGenerated Password:")
        print(password)

except ValueError:
    print("Please enter a valid number.")
