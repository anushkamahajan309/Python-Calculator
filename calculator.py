# Project: Calculator
# Features
# Addition
# Subtraction
# Multiplication
# Division
# Modulus
# Exit option


def add(a,b):
    print(a+b)

def sub(a,b):
    print(a-b)

def multiply(a,b):
    print(a*b)

def divide(a,b):
    print(a/b)

def mod(a,b):
    print(a%b)

while True:
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulus")
    print("6. Exit")

    choice = int(input("Choose an Option: "))

    if choice == 6:
        print("Thankyou for using the calculator.")
        break

    elif choice >= 1 and choice <= 5:
        num1 = int(input("Enter First Number:"))
        num2 = int(input("Enter Second Number: "))

        if choice == 1:
            add(num1,num2)
        
        elif choice == 2:
            sub(num1,num2)

        elif choice == 3:
            multiply(num1,num2)
        
        elif choice == 4:
            divide(num1,num2)

        elif choice == 5:
            mod(num1,num2)
        
        while True:
            user = input("Do you want to continue? (y/n): ").lower()

            if user == "y":
                break

            elif user == "n":
                print("Thank you for using the calculator!")
                exit()

            else:
                print("Invalid Input! Please enter 'y' or 'n'.")

    else:
        print("Invalid Choice")