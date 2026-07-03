import random
import string

length = int(input("Enter password length: "))

uppercase = input("Include uppercase letters? (y/n): ").lower() == "y"
numbers = input("Include numbers? (y/n): ").lower() == "y"
symbols = input("Include special characters? (y/n): ").lower() == "y"

characters = list(string.ascii_lowercase)
password = []

if uppercase:
    password.append(random.choice(string.ascii_uppercase))
    characters.extend(string.ascii_uppercase)

if numbers:
    password.append(random.choice(string.digits))
    characters.extend(string.digits)

if symbols:
    password.append(random.choice(string.punctuation))
    characters.extend(string.punctuation)

while len(password) < length:
    password.append(random.choice(characters))

random.shuffle(password)

print("\nGenerated Password:")
print("".join(password))