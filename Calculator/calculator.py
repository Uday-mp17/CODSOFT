
print("===== Simple Calculator to perform arithmetic operations between 2 numbers =====")

# Input numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Show menu with symbols + names
print("\nChoose Operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice (1/2/3/4): ")

# Perform operation
if choice == "1":
    result = num1 + num2
    print(f"\n{num1} + {num2} = {result}")

elif choice == "2":
    result = num1 - num2
    print(f"\n{num1} - {num2} = {result}")

elif choice == "3":
    result = num1 * num2
    print(f"\n{num1} * {num2} = {result}")

elif choice == "4":
    if num2 != 0:
        result = num1 / num2
        print(f"\n{num1} / {num2} = {result}")
    else:
        print("\nError: Division by zero is not allowed!")

else:
    print("\nInvalid choice! Please select between 1 to 4.")