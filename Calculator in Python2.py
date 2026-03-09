num1 = float(input("Please enter the first number: "))
operator = input("Please enter the operator (+ - * /): ")
num2 = float(input("Please enter the second number: "))

if operator == "+":
    print("Result =", num1 + num2)
elif operator == "-":
    print("Result =", num1 - num2)
elif operator == "*":
    print("Result =", num1 * num2)
elif operator == "/":
    if num2 != 0:
        print("Result =", num1 / num2)
    else:
        print("Cannot divide by zero")
else:
    print("Wong operator, please try again")
