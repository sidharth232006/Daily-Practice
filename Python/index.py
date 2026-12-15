# print("my name is sidharth")
# print("i like pizza")
# print("but this time pizza is littel bit specy")

# -----------------------------------------------------------------
# # Strings
# first_name= "Sidharth"
# food= "pineapple"
# email= "sidharth2326@gmail.com"


# print(first_name)  #those are two diffrent thing 
# print("first_name")    #print in quarts and print without quarts is diffrent

# print(f"Hello {first_name}")
# print(f"Hello")
# print(f"i like {food}")
# print(f"ohh really i also like {food}")
# print(f"Your email is: {email}")
# ------------------------------------------------------------------

# # integers
# age =25
# item=4
# num_of_student= 59

# print(f"you are {age} years old")
# print(f"your are buying {item} items")
# print(f"there is {num_of_student} students in this class")


# ---------------------------------------------------------------

# #Float
# price = 10.99
# gpa = 4.8
# distance = 6.3

# print(f"you run {distance}km in one run")
# print(f"your first sem gpa is {gpa}")
# print(f"The price is ${price}")

#------------------------------------------------------
# #boolean
# is_student= False
# for_sale= True
# is_online=True


# if for_sale:
#     print("Yes, this item is for sale")
# else:
#     print("No, this item is not for sale")


# if is_student:
#     print("you are a student")
# else:
#     print("you are not a student")


# if is_online:
#     print("Yes, someone is online")
# else:
#     print("NO, No buddy is online")

# ----------------------------------------------------------
# # exampale
# name = "sidharth"
# age = 21
# college_name ="technia institute of technology"
# gpa= 7.6
# is_student= True

## Output
# print(f"Your name is {name}")
# print(f"Your age is {age}")
# print(f"Your college name is {college_name}")
# print(f"Your Gpa is: {gpa}")
# if is_student:
#     print("You are a student")
# else:
#     print("You are not a student")
# ------------------------------------------------------------
# #Typecasting
# name = bool(name)

# if name:
#     print(name)
# else:
#     print("Please Enter Your Name!!!")
# ------------------------------------------------------------------

# age1=int(input("Enter Your Age:"))

# if age1 >= 110:
#     print("you are too old for voting.")
# elif  age1 >=18:
#     print("you can apply for voter id card")
# elif age1 < 0:
#         print("you havent't been bron yet.")
# else:
#     print("you are too young for voting.13")

# ---------------------------------------------------------------------
# length = float(input("Enter the lenght:"))
# width = float(input("Enter the width:"))
# hight = float(input("Enter the hight:"))

# volume_of_rectangle =length*width*hight

# print(f"The Area of Rectangle is {volume_of_rectangle}cm².")
# --------------------------------------------------------------

# item=input("what you like to order:")
# price=float(input(f"what is the price of {item}?:"))
# quantity=int(input(f"How many {item} you like to buy:"))
# total=price*quantity

# print(f"You have bought {quantity} x {item}/s.")
# print(f"Your total is {total}")

# -----------------------------------------------------------------

# adjective1 = input("Enter an adjective (description): ")
# noun1 = input("Enter a noun (person, place, thing): ")
# adjective2 = input("Enter an adjective (description): ")
# verb1 = input("Enter a verb ending with'ing':")
# adjective3 = input("Enter an adjective (description): ")

# print(f"Today i went to a {adjective1} zoo.")
# print(f"In an exhibit, I saw a {noun1}")
# print(f"{noun1} was {adjective2} and {verb1}")
# print(f"I was {adjective3}")

# --------------------------------------------------------------------

# import math

# a = float(input("enter side A: "))
# b = float(input("enter side B: "))

# c = math.sqrt(pow(a,2) + pow(b, 2))

# print(f"Side C = {c}")

#----------------------------------------------------------------------

# num =int(input("Enter The Number You Want To Check:"))

# if num>=0:
#         if num== 0:
#             print("Zero")
#         else:
#             print("Positive")
# else:
#     print("Negative")

# -----------------------------------------------------------------

# response = input("Would you like food? (Y/N): ")

# if response == "Y":
#     print("Have some food")
# elif response== "y":
#     print("Have some food")
# else:
#     print("No food for you")

# ------------------------------------------------------------------

operator =input("Enter an operator (+ - * / **):")

if operator in ["+","-","*","/","**"]:
    if operator == "+":
        num1 =float(input("Enter the 1st number:"))
        num2 = float(input("Enter the 2nd number:"))
        result = num1 + num2
        print(f"The Sum of two numbers is: {result}")

    elif operator == "-":
        num1 =float(input("Enter the 1st number:"))
        num2 = float(input("Enter the 2nd number:"))
        result = num1  - num2
        print(f"The Minus of two numbers is: {result}")

    elif operator =="*":
        num1 =float(input("Enter the 1st number:"))
        num2 = float(input("Enter the 2nd number:"))
        result = num1 * num2
        print(f"The Multipication of two numbers is: {result}")

    elif operator =="/":
        num1 =float(input("Enter the 1st number:"))
        num2 = float(input("Enter the 2nd number:"))
        result=num1/num2
        print(f"The Division of two numbers is: {result}")

    else: 
        num1 =float(input("Enter the number:"))
        result=num1**2
        print(f"The square of numbers {num1} is: {result}")

else:
    print("You Enter The Wrong Operator")