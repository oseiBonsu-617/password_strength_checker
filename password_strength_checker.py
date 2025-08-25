import re


def check_password_strength(password):
    strength = 0

    if len(password) >= 8:
        strength += 1
    if re.search('[a-z]', password):
        strength += 1
    if re.search('[A-Z]', password):
        strength += 1
    if re.search('[0-9]', password):
        strength += 1
    if re.search('[@#$%^&*!.,:;?/<>+-]', password):
        strength += 1
    return strength


def main():
    password = input('Enter your password: ')

    if check_password_strength(password) == 5:
        print(f'Your password is Very Strong')
    elif check_password_strength(password) == 4:
        print('Password is Strong')
    elif check_password_strength(password) == 3:
        print('Password is Medium')
    elif check_password_strength(password) == 2:
        print('Password is Weak')
    else:
        print('Password is Very Weak')

if __name__ == '__main__':
    main()