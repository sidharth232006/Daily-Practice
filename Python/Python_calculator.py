#Python calculater

operator =input("Enter an operator (+ - * / **):")

if operator in ["+", "-", "*", "/", "**"]:

    num1 =float(input("Enter the 1st number:"))
    num2 =float(input("Enter the 2nd number:"))

    if operator == "+":
        result = num1 + num2
        print(f"The sum of two numbers is: {result}")

    elif operator == "-":
        result = num1  - num2
        print(f"The Minus of two numbers is: {result}")

    elif operator =="*":
        result = num1 * num2
        print(f"The Multipication of two numbers is: {result}")

    elif operator =="/":
        result=num1/num2
        print(f"The Division of two numbers is: {result}")

    elif operator =="**":
        result1=num1**2
        result2=num2**2
        print(f"The square of numbers {num1} is: {result1}")
        print(f"The square of numbers {num2} is: {result2}")

else:
    print("You Enter The Wrong Operator")