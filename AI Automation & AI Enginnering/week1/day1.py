# Week1 - Python revision & Programming fundamentals

# Day 1 - Variables, Data types, Input/Output

# Variables
name = "Mahathi"
age = 20
branch = 'AIML'
a , b , c = 10,20,30
print(name)
print(age)
print(branch)
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x, y, z)
# single quote is same as double quotes
# case sensitive a != A

# Data types
# int
# float 
# str
# bool 
percentage = 90.5
is_student = True
print(type(name))
print(type(age))
print(type(percentage))
print(type(is_student))

# Input/Output
name = input("Enter name : ")
print("Name = ",name)

# Type conversion
age = input("Enter age: ")
age = int(age)
print(type(age))

## Example
a = 10
b = 20
print(a+b)
a = "10"
b = "20"
print(a+b)


# Practice Questions

# Question 1. Display your name, age and branch
print("Name : ",input("Enter your name:"))
print("Age : ",input("Enter your age:"))
print("Branch : ",input("Enter your branch:"))

# Question 2. Accept two numbers and print their sum
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Sum = ",num1+num2)

# Question 3. Convert Celsius into Fahrenheit
c = float(input("Enter temp in Celsius: "))
f = (c*9/5)+32
print("Temp in Celsius = ",c)
print("Temp in Fahrenheit = ",f)

# Question 4. Calculate the total price of products.
qty = int(input("Enter quantity of products: "))
price = float(input("Enter price of product: "))
total_price = qty*price
print("Total price = ",total_price)

# Question 5. Calculate percentage from five subject marks.
m1 = int(input("Enter marks of subject 1: "))
m2 = int(input("Enter marks of subject 2: "))
m3 = int(input("Enter marks of subject 3: "))
m4 = int(input("Enter marks of subject 4: "))
m5 = int(input("Enter marks of subject 5: "))
total = m1 + m2 + m3 + m4 + m5
percentage = (total / 500) * 100
print("Total marks = ", total)
print("Percentage = ", percentage)


## More data types
# complex
z = 2 + 3j
# list
fruits = ["apple", "banana", "cherry"]
# tuple
colors = ("red", "green", "blue")
# range
numbers = range(1, 10)
# dictionary
person = {"name": "John", "age": 30, "city": "New York"}
# set
unique_numbers = {1, 2, 3, 4, 5}


# random number
import random 
print(random.randrange(1,99))

# Any string is True, except empty strings.
print(bool("Hello"))
# Any number is True, except 0
# (), [], {}, "", the number 0, and the value None --> return False 
print(bool(0))

