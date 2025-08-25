# Validate numbers
while True:
    age_input = input("Enter your age: ")

    if age_input.isdigit():        # checks if input contains only digits
        age = int(age_input)       # convert to integer
        if 0 < age < 120:          # range check
            print(f"Your age is {age}")
            break
        else:
            print("Age must be between 1 and 119.")
    else:
        print("Please enter a valid number.")

# Validate strings
while True:
    name = input("Enter your name: ").strip()  # remove spaces
    if name.isalpha():     # only letters
        print(f"Hello, {name}!")
        break
    else:
        print("Name must contain only letters.")

#  validate multiple options
while True:
    choice = input("Do you want to continue? (y/n): ").lower()
    if choice in ["y", "n"]:
        print(f"You chose {choice}")
        break
    else:
        print("Please enter 'y' or 'n'.")

# Validate format (Simple Checks)
while True:
    email = input("Enter your email: ").strip()
    if "@" in email and "." in email:   # very simple check
        print(f"Your email is {email}")
        break
    else:
        print("Invalid email format.")

# Combine validation (Mini example)
while True:
    username = input("Choose a username (letters only): ").strip()
    if not username.isalpha():
        print("❌ Username must contain only letters.")
        continue
    
    password = input("Enter a password (min 6 chars): ").strip()
    if len(password) < 6:
        print("❌ Password too short.")
        continue
    
    age_input = input("Enter your age: ")
    if not age_input.isdigit():
        print("❌ Age must be a number.")
        continue
    
    age = int(age_input)
    if not (0 < age < 120):
        print("❌ Age must be between 1 and 119.")
        continue
    
    print("✅ Signup successful!")
    break