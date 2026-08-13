# =========================
# Section A: Exception Handling Basics
# =========================
''''
# A1
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print("Result =", result)
except ZeroDivisionError:
    print("Error: You cannot divide by zero.")


# A2
try:
    number = int(input("Enter an integer: "))
    print("You entered:", number)
except ValueError:
    print("Error: Please enter a valid integer.")

# A3
items = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

try:
    index = int(input("Enter index (0-4): "))
    print("Item:", items[index])
except IndexError:
    print("Error: Index is out of range.")

# A4
try:
    number = int(input("Enter an integer: "))
    print("You entered:", number)
except ValueError:
    print("Error: Invalid input.")
else:
    print("Conversion successful!")
# A5
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print("Result =", result)
except ZeroDivisionError:
    print("Error: You cannot divide by zero.")
finally:
    print("Program finished running.")

# =========================
# Section B: Catching Multiple Exceptions & Re-raising
# =========================

# B1
def safe_divide(a, b):
    try:
        result = a / b
        print("Result:", result)
    except (ZeroDivisionError, TypeError):
        print("Error: Cannot divide by zero or invalid data type.")


safe_divide(10, 2)
safe_divide(10, 0)
safe_divide(10, "a")



# B2
def logging_function():
    try:
        number = int(input("Enter a number: "))
        print(100 / number)
    except Exception:
        print("Logging error...")
        raise


# B3
try:
    logging_function()
except Exception as error:
    print("Caller caught the re-raised exception:", error)

# =========================
# Section C: Custom Exceptions
# =========================

# C1
class NegativeNumberError(Exception):
    pass


def check_positive(number):
    if number < 0:
        raise NegativeNumberError("Negative numbers are not allowed.")
    print("Number is valid.")


try:
    value = int(input("Enter a positive number: "))
    check_positive(value)
except NegativeNumberError as error:
    print("Error:", error)


# C2
class InvalidAgeError(Exception):
    def __init__(self, age):
        self.age = age
        super().__init__(f"Invalid age: {age}")


def check_age(age):
    if age < 0 or age > 120:
        raise InvalidAgeError(age)
    print("Age is valid.")


try:
    age = int(input("Enter age: "))
    check_age(age)
except InvalidAgeError as error:
    print("Error:", error)
    print("Invalid value was:", error.age)


# C3
class PasswordError(Exception):
    pass


class PasswordTooShortError(PasswordError):
    pass


class PasswordTooWeakError(PasswordError):
    pass


def validate_password(password):
    if len(password) < 8:
        raise PasswordTooShortError("Password must be at least 8 characters long.")

    if password.isalpha() or password.isdigit():
        raise PasswordTooWeakError("Password must contain both letters and numbers.")

    print("Password is valid.")


try:
    password = input("Enter password: ")
    validate_password(password)
except PasswordError as error:
    print("Password error:", error)


 # shapes.py

import math


def area_circle(radius):
    return math.pi * radius * radius


def area_square(side):
    return side * side


if __name__ == "__main__":
    print("shapes.py is running directly.")       


# main.py
# D1
import shapes

print("Circle area:", shapes.area_circle(5))
print("Square area:", shapes.area_square(4))

# D2
from shapes import area_circle

print("Circle area:", area_circle(6))



# D3
import shapes as sh

print("Circle area:", sh.area_circle(7))
print("Square area:", sh.area_square(3))

#E1

import mathpackage

print(mathpackage.add(2, 3))
print(mathpackage.power(2, 4))

# use_package.py

# E2
from mathpackage import basic, advanced

print("Add:", basic.add(2, 3))
print("Power:", advanced.power(2, 4))




# =========================
# Section F: Standard Library
# =========================


# F1
import os

print("Current working directory:", os.getcwd())
print("Files:", os.listdir())




# F2
import math

number = float(input("Enter a number: "))
print("Square root:", math.sqrt(number))
print("Ceiling value:", math.ceil(number))


# F3
from datetime import date, timedelta

today = date.today()
future_date = today + timedelta(days=7)

print("Today's date:", today)
print("Date after 7 days:", future_date)



# F4
import random

for i in range(5):
    dice = random.randint(1, 6)
    print("Dice roll:", dice)

'''
# F5
import sys

print("Python version:", sys.version)
