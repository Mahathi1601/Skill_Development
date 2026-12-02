# Week1 - Python revision & Programming fundamentals

# Day 3 - Conditions and Loops in Python

# Conditional statements
# if  , if-else , if-elif-else , nested if

marks = 85
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

age = 20
has_id = True
if age >= 18:
    if has_id:
        print("Allowed")
    else:
        print("ID required")
else:
    print("Not eligible")

# conditional expression / ternary expression
a = 2
b = 330
print("A") if a > b else print("B")
# variable = value_if_true if condition else value_if_false

# Loops in Python
# for , while 

for i in range(1,10,2):
    print(i)
for i in range(5,0,-1):
    print(i)
#range(5) -> 0-4
#range(1,5) -> 1-4

i=1
while i<=5:
    print(i)
    i+=1

# break
for i in range(1,6):
    if i==3:
        break
    print(i)
# 1 2

# continue
for i in range(1,6):
    if i==3:
        continue
    print(i)
# 1 2 4 5

# pass
value = 50
if value < 0:
  print("Negative value")
elif value == 0:
  pass # Zero case - no action needed
else:
  print("Positive value")

# Practice questions

# Question 1 : Largest of three numbers
a = int(input())
b = int(input())
c = int(input())
if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)

# Question 2 : Multiplication table
n = int(input())
for i in range(1,11):
    print(n," * ",i," = ",n*i)

# Question 3 : Factorial of a number
n = int(input("Enter a number: "))
fact = 1
for i in range(1, n + 1):
    fact = fact * i
print(fact)

# Question 4 : Number guessing game
secret = 7
while True:
    guess = int(input("Guess the number: "))
    if guess == secret:
        print("Correct!")
        break
    else:
        print("Try again")

# Question 5 : sum of numbers from 1 to N.
n = int(input())
sum = 0
for i in range(1,n+1):
    sum += i
print(sum)

# Question 6 : count the number of digits in integer
n = int(input())
cnt = 0
if n == 0:
    cnt = 1
else:
    n = abs(n)
    while n > 0:
        n //= 10
        cnt += 1
print(cnt)

# Question 7 : reverse of a number.
n = int(input())
rev = 0
while n > 0:
    dig = n % 10
    rev = rev * 10 + dig
    n //= 10
print(rev)


# Question 8 : whether a number is prime.
n = int(input())
if n <= 1:
    print("Not a prime")
else:
    for i in range(2, n):
        if n % i == 0:
            print("Not a prime")
            break
    else:
        print("It is a prime")


# match statement
day = 4
match day:
  case 1:
    print("Monday")
  case 2:
    print("Tuesday")
  case 3:
    print("Wednesday")
  case 4:
    print("Thursday")
  case 5:
    print("Friday")
  case 6:
    print("Saturday")
  case 7:
    print("Sunday")

month = 5
day = 4
match day:
  case 1 | 2 | 3 | 4 | 5 if month == 4:
    print("A weekday in April")
  case 1 | 2 | 3 | 4 | 5 if month == 5:
    print("A weekday in May")
  case _:
    print("No match")

fruits = ["apple", "banana", "cherry"]
for x in fruits:
  if x == "banana":
    break
  print(x)