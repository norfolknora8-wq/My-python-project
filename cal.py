print("1. multiply")
print("2. subtract")
print("3. division")
print("4.add")

choice = input("choose a number: ")

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))

if choice == "1":
    print(a * b)
elif choice == "2":
    print(a - b)
elif choice == "3":
    print(a / b)
elif choice == "4":
    print(a + b)

else:
    print("invalid choice!try again")