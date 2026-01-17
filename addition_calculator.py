print("Welcome to the addition calculator!")
print("Enter \"q\" at any time to quit.\n")

while True:
    num1 = input("Enter the first number: ")
    if num1.lower() == "q":
        break

    num2 = input("Enter the second number: ")
    if num2.lower() == "q":
        break

    try:
        number1 = int(num1)
        number2 = int(num2)
        result = number1 + number2
        print(f"The sum of {number1} and {number2} is {result}.\n")
    except ValueError:
        print("You must enter valid numbers. Please try again.\n")
