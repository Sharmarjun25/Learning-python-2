print("Welcome to the calculator program")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
choice = int(input("Enter a number from (1-4): "))

if choice == 1:
    print("Addition of ", a, " and ", b, " is ", a + b)
elif choice == 2:
    print("Subtraction of ", a, " and ", b, " is ", a - b)
elif choice == 3:
    print("Multiplication of ", a, " and ", b, " is ", a * b)
elif choice == 4:
    print("Division of ", a, " and ", b, " is ", a / b)
else:
    print("Invalid choice, please select a number between 1 and 4")
