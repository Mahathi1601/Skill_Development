# Week1 - Python revision & Programming fundamentals

# Day 2 - Python Strings & Operators

# Strings  - immutable sequence of characters
# both single and double quotes can be used
name = "Aish"
branch = 'AIML'
print("Name : ",name,"and Branch : ",branch)

# multiline strings
sentence = """Helelo ,
Hai,
How are you?"""
print(sentence)

# stings are arrays
# index from 0 to n-1 if coming from left to right
# index from -1 to -n if coming from right to left
print("First character is : ",name[0])
print("Last character is : ",name[-1])
for x in name:
    print(x)

#Slicing
# string[start:end:step]
string = "python programming"
print(string[1:8])

# concatenation
a = "HEllo"
b = "World"
c = a+" "+b
print(c)

#methods
print(len(string))                       #  Length of string
print(string.upper())                    #	Converts to uppercase
print(string.lower())                    #	Converts to lowercase
print(string.capitalize())               #	Capitalizes first character
print(string.title())                    #	Capitalizes each word
print(string.strip())                    #	Removes whitespace from both ends
print(string.replace("python","java"))   #	Replaces substring with another substring
print(string.split(" "))                 # 	Splits a string into a list
print(string.find("programming"))        #  Finds the position of text
print(string.count("p"))                 #  counts occurrences
print(string.startswith("python"))       #  checks starting characters
print(string.endswith("programming"))    #  checks ending characters

# check string
print("python" in string)                #  checks if substring is present
print("python" not in string)            #  checks if substring is not present

# https://www.w3schools.com/python/python_strings_methods.asp

# Operators

# Arithmetic Operators 
# add(+), subtract(-), multiply(*), divide(/), floor divide(//), modulus(%), exponent(**)

#Comparison Operators
# equal(==) , not equal(!=) , greater than(>) , less than(<) , greater than or equal to(>=) , less than or equal to(<=)

# Logical Operators - arithemetic operations
# and , or , not

# Assignment Operators
# assign(=) , add and assign(+=) , subtract and assign(-=) , multiply and assign(*=) , divide and assign(/=) , modulus and assign(%=) , exponent and assign(**=) , floor divide and assign(//=) , &= , |= , ^= , >>= , <<= , :=
# := --> print(x:=3) --> x=3 print(x)

# identity Operators
# is , is not

# Membership Operators
# in , not in

# Bitwise Operators
# and(&) , or(|) , xor(^) , not(~) , left shift(<<) , right shift(>>)

#difference between == and is
# == checks if both variables are equal
# is checks if both variables are the same object in memory


# f-Strings 
# allows us to insert variables directly inside strings
name = "Aish"
age = 20
print(f"My name is {name} and my age is {age}")

price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)

# Practice Questions

# Reverse a string
print(f"Reverse of string is : {"".join(reversed(name))}")
print(f"Reverse of string is : {name[::-1]}")

# Username generator
String = "Mahathi Sabbani"
print(f"Username is : {String.replace(' ','').lower()}")

# marks calculator
sum = 0
for i in range(5):
    marks = int(input("Enter marks: "))
    sum += marks
print(f"Total marks = {sum} and Percentage = {(sum/500)*100}")

# even or odd
num = int(input("Enter a number:"))
if num % 2 == 0:
    print(f"{num} is even")
else:
    print(f"{num} is odd")

# compare two numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: ")) 
if num1 > num2:
    print(f"{num1} is greater than {num2}")
elif num1 < num2:
    print(f"{num1} is less than {num2}")
else:
    print(f"{num1} is equal to {num2}")

# escape characters
# \'  - single quote
# \"  - double quote
# \\  - backslash
# \n  - new line
# \t  - tab
# \r  - carriage return
# \b  - backspace
# \f  - form feed
# \ooo  - octal value
# \xhh  - hex value

# Precedence of operators
# () , ** , +x, -x, ~x , *, /, //, % , +, - , <<, >> , & , ^ , | , ==, != , >, >= , <, <= , not x , and , or
# same precedence --> left to right 