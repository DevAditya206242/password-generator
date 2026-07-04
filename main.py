import random
import string

print("===== Strong Password Generator =====")

length = int(input("Enter password length (minimum 4): "))

if length < 4:
    print("Password length should be at least 4.")
else:
    password = []

    # Ensure at least one of each type
    password.append(random.choice(string.ascii_letters))
    password.append(random.choice(string.digits))
    password.append(random.choice(string.punctuation))

    # Remaining characters
    all_characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    while len(password) < length:
        password.append(random.choice(all_characters))

    # Shuffle password
    random.shuffle(password)

    print("\nGenerated Password:")
    print("".join(password))