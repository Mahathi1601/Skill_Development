# Week1 - Python revision & Programming fundamentals

# Day 5 - Python Functions & Error Handling

# Functions
# resuable code block that performs a particular task

def greet(name):
    print("Hello", name)
greet("Aishu")   # calling a function

def add(a, b):
    return a + b
result = add(10, 20)
print(result)

# parameter --> variable listed inside parentheses in function defintion
# argument --> actual value that is sent to the function when it is called

# default parameters
def greet(name="Student"):
    print("Hello ",name)
greet()
greet("Aish")

# with keyword arguments, the order of the arguments does not matter.
def my_function(animal, name):
  print("I have a", animal)
  print("My", animal + "'s name is", name)
my_function(name = "Buddy", animal = "dog")

# Positional only arguments
#add , / after the arguments
def my_function(name, /):
  print("Hello", name)
my_function("Emil")

# keyword only arguments
# add *, before the arguments
def my_function(*, name):
  print("Hello", name)
my_function(name = "Emil")

#combining both 
# Arguments before / are positional-only, and arguments after * are keyword-only
def my_function(a, b, /, *, c, d):
  return a + b + c + d
result = my_function(5, 10, c = 15, d = 20)
print(result)

# arbitrary arguments - *args
# allows a function to accept any number of positional arguments
# inside function - args becomes a tuple 
def my_function(*kids):
  print("The youngest child is " + kids[2])
my_function("Emil", "Tobias", "Linus")

# arbitrary keyword arguments - **kwargs
# allows a function to accept any number of keyword arguments.
# inside function - kwargs become a dictionary
def my_function(**kid):
  print("His last name is " + kid["lname"])
my_function(fname = "Tobias", lname = "Refsnes")

# combining *args and **kwargs
# order must be regular parameters , *args, **kwargs
def my_function(title, *args, **kwargs):
  print("Title:", title)
  print("Positional arguments:", args)
  print("Keyword arguments:", kwargs)
my_function("User info","Emil","Tobias", age=25, city="NY")

# variable scope --> local / global
y = 100
def display():
    x = 10
    print(y)
    print(x)
display()
print(y)

# can modify global variable inside a function
x = 10
def change():
    global x 
    x = 20
change()
print(x)

# LEGB rule --> Local, Enclosing, Global, Built-in

# Decorator
# function that takes another function as input and returns a new function
def changecase(func):
  def myinner(x):
    return func(x).upper()
  return myinner
@changecase
def myfunction(nam):
  return "Hello " + nam
print(myfunction("John"))

# can use multiple decorators
def changecase(func):
  def myinner():
    return func().upper()
  return myinner
def addgreeting(func):
  def myinner():
    return "Hello " + func() + " Have a good day!"
  return myinner
@changecase
@addgreeting
def myfunction():
  return "Tobias"
print(myfunction())

# Lambda Functions --> small anonymous function written in a single expression
# Syntax --> lambda arguments : expression
def square(n):
    return n*n
print(square(5))
square = lambda n: n*n
print(square(4))
add = lambda a, b: a + b
print(add(10, 20))

numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(odd_numbers)

# Python has a limit on how deep recursion can go. 
# The default limit is usually around 1000 recursive calls.

# Error handling - try and except
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(a / b)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Please enter valid numbers")
finally:
    print("Program execution completed")

#Practice Questions
 
# Question 1 - Factorial using a function
def factorial(n):
  if n == 0 or n == 1:
    return 1
  else:
    return n * factorial(n - 1)
print(factorial(5))

# Question 2 - prime number
import math
def prime(n):
    if n<=1:
        return False
    for i in range(2,math.isqrt(n)+1):
        if n%i==0:
            return False
    return True
print(prime(5))
print(prime(10))
# isqrt(n) --> returns an integer
# sqrt(n)  --> returns a float


# Learn about generators in python
# https://www.w3schools.com/python/python_generators.asp