
usernames = []
passwords = []

while True:
    print("1. Register")
    print("2. Log In")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        new_username = input("Create username: ")
        new_password = input("Create password: ")

        if new_username in usernames:
            print("Username already exists")

        else:
            usernames.append(new_username)
            passwords.append(new_password)

            print("Registration successful")

    elif choice == "2":
        new_username = input("Enter username: ")
        new_password = input("Enter password: ")

        if new_username in usernames:
            index = usernames.index(new_username)

            if passwords[index] == new_password:
                print("Login successful")

            else:
                print("Incorrect password")

        else:
            print("Username not found")

    elif choice == "3":
        print("Exiting program...")
        break

    else:
        print("Invalid choice")
