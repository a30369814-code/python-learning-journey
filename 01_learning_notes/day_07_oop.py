"""Learning notes preserved from Day07.py.
Many examples are intentionally commented so they can be reviewed independently.
"""

# class Student:

#   class_year = 2028
#   num_students = 0

#   def __init__(self, name, age):
#     self.name = name
#     self.age = age
#     Student.num_students += 1

# student1 = Student("Abubaker", 21)
# student2 = Student("Ali", 22)
# student3 = Student("Ali", 22)


# # print(student1.name)
# # print(student1.age)
# # print(student1.class_year)

# print(f"My graduating class of {Student.class_year} has {Student.num_students} Students")
# print(student1.name)
# print(student2.name)
# print(student3.name)






# class Animal:
#   def __init__(self, name):
#     self.name = name
#     self.is_alive = True

#   def eat(self):
#     print(f"{self.name} is eating")

#   def sleep(self):
#     print(f"{self.name} is sleeping")


# class Dog(Animal):
#   def speak(self):
#     print("WOOF!")

# class Cat(Animal):
#   def speak(self):
#     print("MEOW!")

# class Mouse(Animal):
#   def speak(self):
#     print("SQUEEK!")


# dog = Dog("Scooby")
# cat = Cat("Garfield")
# mouse = Mouse("Mickey")


# print(dog.name)
# print(dog.is_alive)
# dog.eat()
# dog.sleep()
# dog.speak()







# Grand class
# class Animal:

#   def __init__(self, name):
#     self.name = name

#   def eat(self):
#     print(f"{self.name} is eating")

#   def sleep(self):
#     print(f"{self.name} is sleeping")


# Parent class
# class Prey(Animal):
#   def flee(self):
#     print(f"{self.name} is fleeing")

# class Predator(Animal):
#   def hunt(self):
#     print(f"{self.name} is hunting")


# Child class
# class Rabbit(Prey):
#   pass

# class Hawk(Predator):
#   pass

# class Fish(Prey, Predator):
#   pass


# rabbit = Rabbit("Bugs")
# hawk = Hawk("Tony")
# fish = Fish("Nemo")

# rabbit.eat()






# class Shape:
#   def __init__(self, color, is_filled):
#     self.color = color
#     self.is_filled = is_filled

#   def describe(self):
#     print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")



# class Circle(Shape):
#   def __init__(self, color, is_filled, radius):
#     super().__init__(color, is_filled)
#     self.radius = radius
  
#   def describe(self):
#     super().describe()
#     print(f"It is a Circle an area of {3.14 * self.radius * self.radius} cm^2")


# class Square(Shape):
#   def __init__(self, color, is_filled, width):
#     super().__init__(color, is_filled)
#     self.width = width
  
#   def describe(self):
#     super().describe()
#     print(f"It is a Square an area of {self.width * self.width} cm^2")


# class Triangle(Shape):
#   def __init__(self, color, is_filled, width, height):
#     super().__init__(color, is_filled)
#     self.width = width
#     self.height = height
  
#   def describe(self):
#     super().describe()
#     print(f"It is a Triangle an area of {self.width * self.height / 2} cm^2")




# Circle = Circle("Red", is_filled=True, radius=5)
# Circle.describe()
# print("----------------------------")

# print(Circle.color)
# print(Circle.is_filled)
# print(f"{Circle.radius} CM")


# print("___________________________")
# Square = Square("Red", is_filled=True, width=6)
# Square.describe()
# print("----------------------------")
# print(Square.color)
# print(Square.is_filled)
# print(f"{Square.width} CM")


# print("___________________________")
# Triangle = Triangle("Red", is_filled=True, width=7, height=8)
# Triangle.describe()
# print("----------------------------")
# print(Triangle.color)
# print(Triangle.is_filled)
# print(f"{Triangle.width} CM")
# print(f"{Triangle.height} CM")







# from abc import ABC, abstractclassmethod

# class Shape:
#   def area(self):
#     pass

# class Circle(Shape):
#   def __init__(self, radius):
#     self.reduce = radius

#   def area(self):
#     return 3.14 * self.reduce ** 2

# class Square(Shape):
#   def __init__(self, side):
#     self.side = side

#   def area(self):
#     return self.side ** 2

# class Triangle(Shape):
#   def __init__(self, base, height):
#     self.base = base
#     self.height = height

#   def area(self):
#     return self.base * self.height * 0.5

# class Pizza(Circle):
#   def __init__(self, topping, radius):
#     super().__init__(radius)
#     self.topping = topping
#     self.radius = radius
  


# Shapes = [Circle(4), Square(5), Triangle(6, 7), Pizza("pepperoni", 15)]

# for shape in Shapes:
#   print(f"{shape.area()}cm²")








# class Animal:
#   alive = True

# class Dpg(Animal):
#   def speak(self):
#     print("WOOF!")

# class Cat(Animal):
#   def speak(self):
#     print("MEOW!")

# class Car:

#   alive = False

#   def speak(self):
#     print("HONK!")


# Animals = [Dpg(), Cat(), Car()]

# for Animal in Animals:
#   Animal.speak()
#   print(Animal.alive)






# class Emploeyee:

#   def __init__(self, name, position):
#     self.name = name
#     self.position = position

#   def get_info(self):
#     return f"{self.name} = {self.position}"

#   @staticmethod
#   def is_valid_position(position):
#     valid_position = ["Manager", "Cashier", "Cook", "Janitor"]
#     return position in valid_position

# Emploeyee1 = Emploeyee("Abubaker", "Manager")
# Emploeyee2 = Emploeyee("Eugune", "Cashier")
# Emploeyee3 = Emploeyee("Ali", "Janitor")


# print(Emploeyee.is_valid_position("Cook"))
# print(Emploeyee1.get_info())
# print(Emploeyee2.get_info())
# print(Emploeyee3.get_info())







# class Student:

#   count = 0
#   total_gpa = 0

#   def __init__(self, name, gpa):
#     self.name = name
#     self.gpa = gpa
#     Student.count += 1
#     Student.total_gpa += gpa

#   def get_info(self):
#     return f"{self.name} {self.gpa}"

#   @classmethod
#   def get_count(cls):
#     return f"Total # of student: {cls.count}"

#   @classmethod
#   def get_average_gpa(cls):
#     if cls.count == 0:
#       return 0
#     else:
#       return f"Average gpa: {cls.total_gpa / cls.count:.2f}"


# Student1 = Student("Abubaker", 3.4)
# Student2 = Student("Ghadah", 3.5)
# Student3 = Student("Ali", 3.6)

# print(Student.get_count())
# print(Student.get_average_gpa())





# class Book:

#     def __init__(self, title, author, num_pages):
#         self.title = title
#         self.author = author
#         self.num_pages = num_pages

#     def __str__(self):
#         return f"'{self.title}' by {self.author}"

#     def __eq__(self, other):
#       return self.title == other.title and self.author == other.author
    
#     def __lt__(self, other):
#       return self.num_pages < other.num_pages
    
#     def __gt__(self, other):
#       return self.num_pages > other.num_pages
    
#     def __add__(self, other):
#       return self.num_pages + other.num_pages
    
#     def __contains__(self, kyewors):
#       return kyewors in self.title or kyewors in self.author

#     def __getitem__(self, kye):
#       if kye == "title":
#         return self.title
#       elif kye == "author":
#         return self.author
#       elif kye == "num_pages":
#         return self.num_pages
#       else:
#         return f"Key {kye} was not found"



# book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
# book2 = Book("The School", "B.B.G Tolkien", 220)
# book3 = Book("Day", "L.L.W Tolkien", 140)

# print(book1)
# print(book1 == book2)
# print(book1 < book2)
# print(book1 + book2)
# print("Hobbit" in book1)
# print("Tolkien" in book1)
# print(book1['title'])
# print(book1['author'])
# print(book1['num_pages'])
# print(book1['audio'])




# class Rectangle :
#   def __init__(self, width, height):
#     self._width = width
#     self._height = height
  
#   @property
#   def width(self):
#     return f"{self._width:.if} cm"

#   @property
#   def height(self):
#     return f"{self._height:.if} cm"

#   @width.setter
#   def width(self, new_width):
#     if new_width > 0:
#       self._width = new_width
#     else:
#       print("width must greater than 0")

#   @height.setter
#   def height(self, new_height):
#     if new_height> 0:
#       self._height = new_height
#     else:
#       print("height must greater than 0") 

# rectangle = Rectangle(3, 4)

# rectangle.width = 0

# print(rectangle._width)
# print(rectangle._height)





