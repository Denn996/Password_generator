
#!usr/bin/env python3
import random
import string

print("*" * 25)
print("    PASSWORD GENERATOR    ")
print("*" * 25)

password_length = int(input("Enter password length: "))



if password_length >= 8 and password_length <= 16:
    print(f"password length is: {password_length}")
        
else:
    print("Password length must be between 8 and 16 characters.")


print("Select password type:")
print("1. uppercase letters")
print("2. lowercase letters")
print("3. digits")
print("4. special characters")
        
password_type = int(input("Enter password type (1-4): "))

password_characters = ""
if '1' in str(password_type):
    password_characters += string.ascii_uppercase
if '2' in str(password_type):
    password_characters += string.ascii_lowercase
if '3' in str(password_type):
    password_characters += string.digits
if '4' in str(password_type):
    password_characters += string.punctuation

password = ''.join(random.choice(password_characters) for i in range(password_length))
print(f"Generated password: {password}")