import random
import string

password = {}

# Load existing passwords from file
try:
    with open("passwords.txt", "r") as f:
        for line in f:
            website, pwd = line.strip().split(":")
            password[website] = pwd 
except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*()_+"
    password = "".join(random.choice(chars) for _ in range(8))
    return password

while True:
    print("\n---PERSONAL PASSWORD MANAGER---")
    print("1. Save Password")
    print("2. View Passwords")
    print("3. Generate Password")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        site = input("Enter the site name: ")
        pwd = input("Enter your password: ")
        password[site] = pwd

        with open("passwords.txt", "w") as f:
            f.write(f"{site} : {pwd}\n")

        print("Saved!")

    elif choice == "2":
        if not password:
            print("Nothing to show!")
        else:
            for site, pwd in password.items():
                print(f"{site}:{pwd}")

    elif choice == "3":
        print(f"Password generated {generate_password}!")

    elif choice == "4":
        print("Exiting.....")
        break

    else:
        print("Invalid Input")