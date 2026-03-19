import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

print("🔐 Password Generator")

while True:
    try:
        length = int(input("Enter password length: "))
        if length < 4:
            print("Password should be at least 4 characters!")
            continue
    except ValueError:
        print("Please enter a valid number!")
        continue

    generated_password = generate_password(length)
    print("\nYour Generated Password:")
    print(generated_password)
    print("\n")

    again = input("Generate another password? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye!")
        break
