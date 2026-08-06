"""Learning notes preserved from Day03.py.
Many examples are intentionally commented so they can be reviewed independently.
"""

# p1=3.14159
# p2=-987.65
# p3=12.34
# p4=30000.3422
# print(f"p1 is: {p1:+,.2f}")
# print(f"p2 is: {p2:+,.2f}")
# print(f"p3 is: {p3:+,.2f}")
# print(f"p4 is: {p4:+,.2f}")


# if loop
# name =input("Enter your name: ")
# if name =="":
#   print("You did not enter any name!")
# else:
#   print(f"Hello {name}")


# While loop
# name =input("Enter your name: ")
# while name =="":
#     print("You did not enter any name!")
#     name =input("Enter your name: ")
# print(f"Hello {name}")


# While lppp age
# age =int(input("Enter your age: "))
# while age<0:
#   print("you did not porn yet")
#   age =int(input("Enter your age: "))
# print(f"your age is: {age} yaer ")


# While lppp food
# food=input("what food you like (q to quite): ")
# while food!="q":
#   print(f"food you like is: {food}")
#   food=input("what another food you like (q to quite): ")
# print("bye")


# While lppp with 2 cond
# num=int(input("enter number between 1-10: "))
# while num < 1 or num > 10 :
#   print(f"{num} is not valid")
#   num=int(input("enter number between 1-10: "))
# print(f"num is {num}")


# Compound intrest calculater
# Rate=0
# Principle=0
# Time=0
# while True:
#   Principle=float(input("Enter the principle amount: "))
#   if Principle < 0:
#     print("Principle can not be less 0")
#   else:
#     break

# while True:
#   Rate=float(input("Enter the intrest Rate: "))
#   if Rate < 0:
#     print("Rate can not be less 0")
#   else:
#     break

# while True:
#   Time=float(input("Enter the Time in years: "))
#   if Time < 0:
#     print("Time can not be less 0")
#   else:
#     break
  
# T=Principle*pow((1+Rate/100), Time)
# print(f"The Compound intrest is: ${T:.2f} ")
# Compound_Interest = T - Principle
# print(f"The Compound interest is: ${Compound_Interest:.2f}")


# Time sleep
# import time
# my_time=int(input("Enter time in S: "))
# for x in range(my_time, 0, -1):
#   seconds = x % 60
#   minuts = int(x/60)%60
#   hours = int(x/3600)
#   print(f"{hours}:{minuts}:{seconds}")
#   time.sleep(1)
# print("time's up")


# # Number
# Number = int(input("Enter your number: "))
# Anal = Number%2
# if Number > 0:
#   print(f"{Number} is Positive")
# elif Number < 0:
#   print(f"{Number} is Negative")
# else:
#   print(f"{Number} is Zero")

# if Anal == 0:
#   print(f"{Number} is even")
# else:
#   print(f"{Number} is odd")


# Bank
# Account = 1000
# while True:
#   User = input("Inter true to enter the system or no to back: ")
#   if User == "no":
#     print("Thank you")
#     break
  
#   if User == "true":
#     while True:
#       process=input("enter Check Balance, Deposit, Withdraw, Back: ")
#       if process== "Check Balance":
#         print(f"you have {Account}$")

#       elif process== "Deposit":
#         Deposit_Amount=int(input("Enter how much you wiil Deposit_Amount: "))
#         if Deposit_Amount <= 0:
#           print("can not be 0 or - ")
#         else:  
#           A= Deposit_Amount + Account
#           print(f"the new accountis {A}")
#         Account = Account + Deposit_Amount


#       elif process== "Withdraw":
#         Withdraw_Amount=int(input("Enter how much you wiil Withdraw_Amount: "))
#         if Withdraw_Amount > Account:
#           print("ammount of withdraw can not be more you have! ")
#         elif Withdraw_Amount <= 0:
#           print("can not be 0 or - ")
#         else:
#           B= Account - Withdraw_Amount
#           print(f"the new accountis {B}")
#         Account = Account - Withdraw_Amount

      
#       elif process== "Back":
#         break
      
#       else:
#         print("This is wrong")
  






# List = [] ordered andd changeable 
# set = {} unordered and immutable
# table = () ordered and unchangeable




# fruites = ["apple", "orange", "panan"]
# print(len(fruites))
# print("panan" in fruites)
# fruites.sort()
# print(fruites)




# foods = []
# prices = []
# total = 0

# while True:
#   food = input("Enter a food to buy (q to quit): ")
#   if food.lower() == "q":
#     break
#   else:
#     price = float(input("Enter the price of a {food}: $ "))
#     foods.append(food)
#     prices.append(price)
# print("\n---- YOUR CART ----")
# for i in range(len(foods)):
#   print(f"{foods[i]:<10} ${prices[i]:.2f}")

# print("---------------")
# total = sum(prices)
# print(f"your total is: ${total:.2f}")



# secret = 17
# attempts = 0
# while attempts < 5:
#   User=int(input("Guess the secret number : "))
#   if User<secret:
#     print("Too low")
#     attempts += 1
#   elif User>secret:
#     print("Too high")
#     attempts += 1
#   elif User == secret:
#     print("Congratulations!")
#     break
# if attempts == 5 and User != secret:
#   print("GG")



# menu = { "Pizza": 20, "Burger": 15, "Fries": 15, "Cola": 2}
# pizza = 20
# burgwr = 15
# Fries = 15
# Cola = 2
# while True:
#   menu = input("Enter a food to buy Pizza, Burger,Fries, Cola or (q to quit): ")
#   if menu.lower() == "q":
#     break
#   else:
#     print("\n---- YOUR CART ----")
#     for i in range(len(menu)):
#       print(f"{menu[i])
#   print("---------------")
#   total = sum(menu)
# print(f"your total is: ${total:.2f}")






# menu = { "Pizza": 20, "Burger": 15, "Fries": 15, "Cola": 2}
# orders = []
# total = 0

# while True:
#     item = input("Enter a food to buy Pizza, Burger,Fries, Cola or (q to quit) : ")
#     if item == "q":
#       break
#     elif item.lower() == "done":
#         break
    
#     if item in menu:
#         orders.append(item)
#     else:
#       print("Item not on the menu, try again.")

# print("\nYour Order\n")

# for item in orders:
#     price = menu[item]
#     total += price
#     print(f"{item:<10} {price}")

# print(f"\nTotal = {total}")





