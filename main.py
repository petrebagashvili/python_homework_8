# სავარჯიშო 1
class bankAccount:
    def __init__(self, balance,owner):
        self.__owner = owner
        self.__balance = balance
    def deposit(self, amount):
        self.__balance += amount
    def withdraw(self, amount):
        if self.__balance >= amount and amount > 0:
            self.__balance -= amount
        else:
            print("You don't have enough money!")

# სავარჯიშო 2
class ShoppingCart:
    def __init__(self):
        self.__items = []
    def __len__(self):
        return len(self.__items)
    def __eq__(self, other):
        return len(self) == len(other)

cart1 = ShoppingCart(["apple", "banana"])
cart2 = ShoppingCart(["milk", "bread"])
print(cart1 == cart2)
cart3 = ShoppingCart(["apple", "banana", "orange"])
print(cart1 == cart3)
cart4 = ShoppingCart(["milk", "bread", "eggs", "juice"])
print(cart1 == cart4)

# სავარჯიშო 3
from dataclasses import dataclass
@dataclass
class Book:
    title: str
    author: str
    year: int

    def is_classic(self):
        return True if self.year < 1970 else False

book1 = Book("1984", "George Orwell", 1949)
print(book1.title, "->", book1.is_classic())

# სავარჯიშო 4
class Person:
    def __init__(self, name, age):
        self.name = name
    def __del__(self):
        print("Person removed")
person1 = Person("Petre")
del person1

# სავარჯიშო 5
class Temperature:
    def __init__(self, celsius):
        self.__celsius = celsius
    @property
    def celsius(self):
        return self.__celsius
    @celsius.setter
    def celsius(self, value):
        self.__celsius = value
    @property
    def fahrenheit(self):
        return (self.celsius * 9 / 5) + 32

temp = Temperature(25)
print("Celsius:", temp.celsius)
print("Fahrenheit:", temp.fahrenheit)

# სავარჯიშო 6
class CustomList:
    def __init__(self, items):
        self.__items = items
    def __getitem__(self, index):
        return self.__items[index]
    def __setitem__(self, index, value):
        self.__items[index] = value
    def __iter__(self):
        return iter(self.__items)
items = []

while True:
    value = input("Please input list item (type 'stop' to finish): ")
    if value == "stop":
        break
    items.append(value)

my_list = CustomList(items)

for item in my_list:
    print(item)
# სავარჯიშო 7
class Refrigerator:
    def __init__(self, items):
        self.items = items

    def __contains__(self, item):
        return item in self.items

    def __str__(self):
        return f"Fridge with {len(self.items)} items"

    def __del__(self):
        print("Fridge unplugged!")
fridge = Refrigerator(["milk", "eggs", "cheese"])
print("milk" in fridge)
print("bread" in fridge)
print(fridge)
del fridge
# სავარჯიშო 8
class FunnyCalculator:
    def __add__(self, other):
        return "Why are you adding numbers? Just buy a calculator"

    def __mul__(self, other):
        return "Multiplication is too mainstream..."

    def __rtruediv__(self, other):
        if other == 0:
            return "ZeroDivisionError? Nah, let’s just say infinity"
        return "Division attempted, but this calculator is too funny for math"

    def __str__(self):
        return "I’m the funniest calculator in Python!"

calc = FunnyCalculator()
print(calc + 5)
print(calc * 2)
print(10 / calc)
print(calc)
