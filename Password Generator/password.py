import random
import string

# taking length of password as input from user
length = int(input("Enter length of password: "))

# combining letters, digits, and special characters
characters = string.ascii_letters + string.digits + string.punctuation

password = ""
for i in range(length):
    password += random.choice(characters) # choosing random characters
print("Generated Password:", password)