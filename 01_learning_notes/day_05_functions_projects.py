"""Learning notes preserved from Day05.py.
Many examples are intentionally commented so they can be reviewed independently.
"""

# import random

# lowest_num = 1
# highest_num = 100
# answer = random.randint(lowest_num, highest_num)
# guesses = 0
# is_running = True

# print("Python Number Gussing Game")
# print(f"Select a number between {lowest_num} and {highest_num}")

# while is_running:
#   guess = input("Enter your guess: ")

#   if guess.isdigit():
#     guess = int(guess)
#     guesses += 1

#     if guess < lowest_num or guess > highest_num:
#       print("That number is out of range")
#       print(f"plesase select a number between {lowest_num} and {highest_num}")

#     elif guess < answer:
#       print("too low try again")
#     elif guess > answer:
#       print("Too high tey again")
#     else:
#       print(f"CORRECT THE ANSWER WAS {answer}")
#       print(F"number of guesses: {guesses}")
#       is_running = False

#   else:
#     print("Invalid guess")
#     print(f"plesase select a number between {lowest_num} and {highest_num}")





# import random

# options = ("Rock", "Paper", "Scissors")
# running = True

# while running:
#     player = None
#     computer = random.choice(options)

#     while player not in options:
#         player = input("Enter a choice (Rock, Paper, Scissors): ").capitalize()

#     print(f"Player: {player}")
#     print(f"Computer: {computer}")

#     if player == computer:
#         print("It's a tie!")
#     elif (
#         (player == "Rock" and computer == "Scissors")
#         or (player == "Paper" and computer == "Rock")
#         or (player == "Scissors" and computer == "Paper")
#     ):
#         print("You win!")
#     else:
#         print("You lose!")

#     play_again = input("\nPlay again? (y/n): ").lower()
#     if play_again != "y":
#         running = False

# print("Thanks for playing!")




# import random

# # print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")
# # ● ┌ ─ ┐ │ └ ┘

# "┌─────────┐"
# "│         │"
# "│         │"
# "│         │"
# "└─────────┘"

# dice_art = {
#   1: ("┌─────────┐", 
#       "│         │", 
#       "│    ●    │", 
#       "│         │", 
#       "└─────────┘"),
#   2: ("┌─────────┐", 
#       "│ ●       │", 
#       "│         │", 
#       "│       ● │", 
#       "└─────────┘"),
#   3: ("┌─────────┐", 
#       "│ ●       │", 
#       "│    ●    │", 
#       "│       ● │", 
#       "└─────────┘"),
#   4: ("┌─────────┐", 
#       "│ ●     ● │", 
#       "│         │", 
#       "│ ●     ● │", 
#       "└─────────┘"),
#   5: ("┌─────────┐", 
#       "│ ●     ● │", 
#       "│    ●    │", 
#       "│ ●     ● │", 
#       "└─────────┘"),
#   6: ("┌─────────┐", 
#       "│ ●     ● │", 
#       "│ ●     ● │", 
#       "│ ●     ● │", 
#       "└─────────┘"),
# }

# dice = []
# total = 0
# num_of_dice = int(input("How many dice"))

# for die in range(num_of_dice):
#   dice.append(random.randint(1, 6))


# for die in range(num_of_dice):
#   for line in dice_art.get(dice[die]):
#     print(line)


# for line in range(5):
#   for die in dice:
#     print(dice_art.get(die)[line], end="")
#   print()


# for die in dice:
#   total += die
# print(f"total: {total}")



# def happy_birthday(name, age):
#   print(f"Happy birthday to {name}!")
#   print(f"You are {age} years old!")
#   print(f"Happy birthday to {name}")
#   print()

# happy_birthday("Bro", 20)
# happy_birthday("Abubaker", 21)
# happy_birthday("Ghadah", 21)




# def display_invoice(userName, Amount, due_date):
#   print(f"Hello {userName}")
#   print(f"your bill of {Amount:.2f} is due: {due_date}")

# display_invoice("Ali", 29000.2233, "01/03")



# def add(x, y):
#   z = x + y
#   return z

# def subtract(x, y):
#   z = x - y
#   return z

# def multiplay(x, y):
#   z = x * y
#   return z

# def divide(x, y):
#   z = x / y
#   return z

# print(add(2, 3))
# print(subtract(2, 3))
# print(multiplay(2, 3))
# print(divide(2, 3))



# def create_name(first, last):
#   first = first.capitalize()
#   last = last.capitalize()
#   return first + " " + last

# full_name = create_name("abubaker", "baobaid")
# print(full_name)



# def net_price(list_price, discount=0, tax=0.15):
#   return list_price * (1 - discount) * (1 + tax)

# print(net_price(500,))
# print(net_price(500, 0.1))



# import time

# def count(end, start=0):
#   for x in range(start, end+1):
#     print(x)
#     time.sleep(1)
#   print("DONE!")

# count(30, 15)




# def hello(greeting, title, first, last):
#   print(f"{greeting} {title}{first} {last}")

# hello("Hello", title="Mr", last="Abubaker", first="Baobaid")




# def add(*args):
#   total = 0
#   for arg in args:
#     total += arg
#   return total

# print(add(1, 44, 3, 5, 6))




# def display_name(*args):
#   for arg in args:
#     print(arg, end=" ")
# display_name("Eng", "Abuabaker", "Baobaid")




# def shipping_label(*args, **kwargs):
#   for arg in args:
#     print(arg, end=" ")

#   print()

  # print(f"{kwargs.get('street')}")

  # for value in kwargs.values():
  #   print(value, end=" ")

# shipping_label("Eng.", "Abubaker", "Baobaid", "III",
# street="123 Fake St.",
# apt="100",
# city="Detroit",
# state="MI",
# zip="54321")



# numbers = [1, 2, 3, 4, 5]

# for number in reversed(numbers):
#   print(number, end= " - ")



# doubles = []
# for x in range(1, 11):
#   doubles.append(x * 2)
# print(doubles)




# doubles = [x * 2 for x in range(1, 11)]
# triples = [y * 3 for y in range(1, 11)]
# squares = [z * z for z in range(1, 11)]

# print(doubles, end= " - ")
# print(triples, end= " - ")
# print(squares)



# numbers = [1, -2, 3, -4, 5, -6]
# positive_nums = [num for num in numbers if num >=0]
# negative_nums = [num for num in numbers if num <0]
# even_nums = [num for num in numbers if num % 2 == 0]
# odd_nums = [num for num in numbers if num % 2 == 1]

# print(f"positive numbers are: {positive_nums}", end= " - ")
# print(f"negative numbers are: {negative_nums}", end= " - ")
# print(f"even numbers are: {even_nums}", end= " - ")
# print(f"off numbers are: {odd_nums}")






# def day_of_week(day):
#   match day:
#     case 1:
#       return "It is Sunday"
#     case 2:
#       return "It is Moday"
#     case 3:
#       return "It is Tuesday"
#     case 4:
#       return "It is Wednsday"
#     case 5:
#       return "It is Thursday"
#     case 6:
#       return "It is Fraiday"
#     case 7:
#       return "It is Saturday"
#     case _:
#       return "Not a valid day"

# print(day_of_week(2))






# def day_of_week(day):
#   match day:
#     case "Sunday" | "Saturday":
#       return True
#     case "Moday" | "Tuesday" | "Wednsday" | "Thursday" | "Fraiday":
#       return False
#     case _:
#       return False

# print(day_of_week("Sunday"))





# import math
# import math as m
# from math import e

# a, b, c, d, e = 1, 2, 3, 4, 5

# print(math.e ** a)
# print(math.e ** b)
# print(math.e ** c)
# print(math.e ** d)
# print(math.e ** e)






# def show_balance(balance):
#   print("*************************")
#   print(f"your balance is ${balance:.2f}")
#   print("*************************")

# def deposit():
#   print("*************************")
#   amount = float(input("enter an amount to be deposited: "))
#   print("*************************")

#   if amount < 0:
#     print("*************************")
#     print("That not a valid amount")
#     print("*************************")
#     return 0
#   else:
#     return amount

# def withdraw(balance):
#   print("*************************")
#   amount = float(input("Enter amount to be withdraw: "))
#   print("*************************")
#   if amount > balance:
#     print("*************************")
#     print("Insufficient funds")
#     print("*************************")
#     return 0
#   elif amount < 0:
#     print("*************************")
#     print("Anount must be greater than 0")
#     print("*************************")
#     return 0
#   else:
#     return amount


# def main():
#   balance = 0
#   is_running = True

#   while is_running:
#     print("*************************")
#     print("   Bank programe   ")
#     print("*************************")


#     print("Manking Program")
#     print("1.Show Balance")
#     print("2.Deposit")
#     print("3.Withdraw")
#     print("4.Exit")

#     choice = input("Enter your choice (1-4): ")

#     if choice == '1':
#       show_balance(balance)
#     elif choice == '2':
#       balance += deposit()
#     elif choice == '3':
#       balance -= withdraw(balance)
#     elif choice == '4':
#       is_running = False
#     else:
#       print("*************************")
#       print("That is not valid choice")
#       print("*************************")

#   print("*************************")
#   print("Thank you have a nice day")
#   print("*************************")


# if __name__ == "__main__":
#   main()





# import random

# def spin_row():
#   Symbols = ['🍒', '🍉', '🍋', '🔔', '⭐️',]

#   return [random.choice(Symbols) for _ in range(3)]


# def print_row(row):
#   print("****************")
#   print(" | ".join(row))
#   print("****************")

# def get_payout(row, bet):
#   if row[0] == row[1] == row[2]:
#     if row[0] == '🍒':
#       return bet * 3
#     elif row[0] == '🍉':
#       return bet * 4
#     elif row[0] == '🍋':
#       return bet * 5
#     elif row[0] == '🔔':
#       return bet * 10
#     elif row[0] == '⭐️':
#       return bet * 20
#   return 0


# def main():
#   balance = 100

#   print("*****************************")
#   print(" Welcom to python Slots ")
#   print("Symbols: 🍒 🍉 🍋 🔔 ⭐️")
#   print("*****************************")


#   while balance > 0:
#     print(f"Current balance: ${balance}")

#     bet = input("Place your bet amount: ")

#     if not bet.isdigit():
#       print("Please enter a valid number")
#       continue
    
#     bet = int(bet)

#     if bet > balance:
#       print("insufficient funds")
#       continue

#     if bet <= 0:
#       print("Bet must be greater than 0")
#       continue
    
#     balance -= bet 

#     row = spin_row()
#     print("Spinning..\n")
#     print_row(row)

#     payout = get_payout(row, bet)

#     if payout > 0:
#       print(f"You won ${payout}")
#     else:
#       print("Sorry you lost this round")

#     balance += payout

#     play_again = input("Do you want play again? (Y/N): ").upper()

#     if play_again != 'Y':
#       break

#   print("*************************************************")
#   print(f"Game over! your final balance is ${balance}")

# if __name__ == '__main__':
#   main()







# import random
# import string

# chars = " " + string.punctuation + string.digits + string.ascii_letters


# chars = list(chars)
# kye = chars.copy()

# random.shuffle(kye)

# print(f"chars: {chars}")
# print(f"kye: {kye}")


# Encrypt
# plain_text = input("Enter a masseg to encrypt: ")
# cipher_text = ""

# for letter in plain_text:
#   index = chars.index(letter)
#   cipher_text += kye[index]

# print(f"original message: {plain_text}")
# print(f"Encrypte message: {cipher_text}")


# DECRYPT
# cipher_text = input("Enter a masseg to Decrypt: ")
# plain_text = ""

# for letter in cipher_text:
#   index = kye.index(letter)
#   plain_text += chars[index]

# print(f"Encrypte message: {cipher_text}")
# print(f"original message: {plain_text}")









# import random

# words = ("apple", "orange", "banana", "coconut", "pineaplle")


# hangman_art = {0: ("   ", 
# "   ", 
# "   "),
#  1: (" o ", 
# "   ", 
# "   "),
#   2: (" o ", 
# " | ", 
# "   "),
#    3: ("  o ", 
# " /| ", 
# "   "),
#     4: ("  o ", 
# " /|\\ ", 
# "   "),
#      5: ("  o ", 
# " /|\\ ", 
# " / "),
#       6: ("  o  ", 
# " /|\\ ", 
# " / \\ ")}



# def display_man(wrong_guesses):
#   for line in hangman_art[wrong_guesses]:
#     print(line)

# def display_hint(hint):
#   print(" ".join(hint))

# def display_answer(answer):
#   print(" ".join(answer))

# def main():
#   answer = random.choice(words)
#   hint = ["_"] * len(answer)
#   wrong_gusses = 0
#   guessed_letters = set()
#   is_running = True


#   while is_running:
#     display_man(wrong_gusses)
#     display_hint(hint)
#     guess = input("Enter a letter: ").lower()


#     if len(guess) != 1 or not guess.isalpha():
#       print("Invalid input")
#       continue

#     if guess in guessed_letters:
#       print(f"{guess} is aready guessed")
#       continue

#     guessed_letters.add(guess)


#     if guess in answer:
#       for i in range(len(answer)):
#         if answer[i] == guess:
#           hint[i] = guess
#     else:
#       wrong_gusses += 1

#     if "_" not in hint:
#       display_man(wrong_gusses)
#       display_answer(answer)
#       print("YOU WIN!")
#       is_running = False

#     elif wrong_gusses >= len(hangman_art) - 1:
#       display_man(wrong_gusses)
#       display_answer(answer)
#       print("YOU LOSE")
#       break

# if __name__=="__main__":
#   main()



