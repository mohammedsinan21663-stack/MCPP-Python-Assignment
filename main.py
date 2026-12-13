
# Main Program Using mymath Module

import mymath

while True:
    print("\n===== MATHEMATICAL OPERATIONS =====")
    print("1. Factorial")
    print("2. Check Prime Number")
    print("3. Reverse Number")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "4":
        print("Program closed.")
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid choice. Try again.")
        continue

    try:
        num = int(input("Enter a number: "))
    except ValueError:
        print("Please enter a valid integer.")
        continue

    if choice == "1":
        print("Factorial:", mymath.factorial(num))

    elif choice == "2":
        if mymath.is_prime(num):
            print(num, "is a Prime Number.")
        else:
            print(num, "is not a Prime Number.")

    elif choice == "3":
        print("Reversed Number:", mymath.reverse_number(num))
