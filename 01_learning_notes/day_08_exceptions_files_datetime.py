"""Learning notes preserved from Day08.py.
Many examples are intentionally commented so they can be reviewed independently.
"""

# def add_sprinkles(func):
#   def wrapper():
#     print("you add sprinkless")
#     func()
#   return wrapper

# def add_food(func):
#   def wrapper():
#     print("hello world")
#     func()
#   return wrapper


# @add_sprinkles
# def get_ice_cream():
#   print("Here is your ice cream")


# @add_food
# def I_Love_Ice():
#   print("Abubaker my hero")


# get_ice_cream()
# print("------------")
# I_Love_Ice()








# try:
#     number = int(input("Enter a number: "))
#     print(1 / number)

# except ValueError:
#     print("Please enter a valid number.")

# except ZeroDivisionError:
#     print("You can't divide by zero.")

# finally:
#     print("Program finished.")






# txt_data = "I like pizza!"

# file_path = "output.txt"

# with open(file_path, "w") as file:
#   file.write(txt_data)
#   print(f"txt file '{file_path}' was created")






# import datetime

# date = datetime.date(2026, 8, 25)
# today = datetime.date.today()

# time = datetime.time(12, 30, 0)
# now = datetime.datetime.now()

# now = now.strftime("%H:%M:%S | %m/%d/%Y")

# target_datetie = datetime.datetime(2004, 8, 25, 12, 30, 1)
# current_datetime = datetime.datetime.now()

# if target_datetie < current_datetime:
#   print("target date has passed")
# else:
#   print("target date has NOT passed")


# print(now)



# import time
# import datetime
# import pygame

# def set_alarm(alarm_time):
#   print(f"Alarm set for {alarm_time}")

# if __name__ == "__main__":
#   alarm_time = input("Enter the alarm time (HH:MM:SS): ")
#   set_alarm(alarm_time)