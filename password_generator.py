import random

def user_validation():
    while True:
        length_of_password = input('Enter the length of the password: ')

        if length_of_password.isalpha():
            return 'Invalid input!'
        else:
            return int(length_of_password)

   

print(user_validation())
# while True:

#     user = user_validation()

#     if user == 