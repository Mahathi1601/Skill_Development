# Week1 - Python revision & Programming fundamentals

# Day 4 - Python Collections

# Lists  []
# store multiple values in single variable
# ordered , mutable, allows duplicate values , supports indexing
numbers = [10, 20, 30, 40]
print(numbers)
print(numbers[2])
print(len(numbers))
print(type(numbers))
print(numbers[:2])
print(numbers[2:])
print(numbers[-3:-1])    # search from end
numbers.append(50)       # Add an element
# use list1.extend(list2) to add list1 after list2
# join 2 lists -->  new_list = list1+list2 / append / extend
numbers.insert(1, 15)    # Insert at index 1
numbers.remove(30)       # Remove value 30
# can use del numbers[index] to remove
# to remove entire list use del numbers
# to keep list but remove list elements use numbers.clear()
numbers.pop()            # Remove last element
numbers.sort()           # Sort ascending
numbers.sort(reverse=True) # sort descending
numbers.reverse()        # Reverse list
print(numbers)
for i in numbers:
    print(i)
numbers.count(30)        # Returns the number of elements with the specified value

# looping using list comprehension
thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]

# iterable
newlist = [x for x in range(10)]

# expression
newlist = [x.upper() for x in fruits]

# copying 
list2 = numbers.copy() 
list3 = list(numbers)

# Tuples  ()
# ordered , immutable , allows duplicates, supports indexing 
# similar to list but can't change after creation
# can contain different data types
tup = ("abc",34, True,40)
print(type(tup))
colors = ("red", "blue", "green")
print(colors[0])
print(len(colors))
# colors[0] = "yellow"   --> TypeError

# appending method in tuple -->  no append() method 
# convert into list and then add and then convert into tuple
# add tuple to tuple --> tuple1+=tuple2 

# packing & unpacking
fruits = ("apple", "banana", "cherry")    #packing
(green, yellow, red) = fruits             #unpacking

# using asterisk*
fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
(green, yellow, *red) = fruits
print(green)   # apple
print(yellow)   # banana
print(red)      # cherry , strawberry , raspberry

# multiply tuples
fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2
print(mytuple) # ('apple', 'banana', 'cherry', 'apple', 'banana', 'cherry')

# methods
# count() 
# index()

# Sets  {}
# stores unique values
# unordered , mutable, removes duplicates, no indexing
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a)
print(a.union(b))           # can also use a|b to join 2 sets
print(a.intersection(b))    # can also use a&b 
print(a.difference(b))      # can also use a-b 
print(a.symmetric_difference(b))   # returns elements that are not in both sets --> can also us a^b
# methods to eliminate duplicates --> intersection_update() , difference_update() , symmetric_difference_update()
# add() --> to add single item 
# update()  -> adding another set/tuple/list into current set
# remove() , discard() , pop() , clear() , del()

# frozen set --> immutable version of set

# methods --> isdisjoint() , issubset() , issuperset()

# Dictionary {key:value}
# stores data in key-value pairs
# ordered , mutable , keys can't be duplicate, access by key
student = {
    "name": "Mahathi",
    "age": 20
}
print(student["name"])
student["marks"] = 90       # Add new key-value pair
student["age"] = 21         # Update value
print(student)
student.pop("age")          # Remove a key
# popitem()  --> to remove last item
# del / clear() --> can be used
print(student)
for key, value in student.items():
    print(key, ":", value)
# get(key)      --> return the value of the key
# keys()        --> return list of all keys in dict
# values()      --> return list of all values in dict
# items()       --> return list of key:value pairs in dict
# copy()        --> makes copy of dict

# nested dictionaries
# c1 , c2 , c3 --> dictionaries
main_dict = {
    "c1" : c1,
    "c2" : c2,
    "c3" : c3
}

# methods in dictionaries
# fromkeys() --> Returns a dictionary with the specified keys and value
# setdefault()  -> Returns the value of the specified key. If the key does not exist: insert the key, with the specified value


# Practice Questions

 # Question 1 : Find the maximum and minimum number in a list.
arr = [3 , 5 , 9, 5, 0, 10, 7]
print(f"Min : {min(arr)}")
print(f"Max : {max(arr)}")

# Question 2 : Remove duplicate elements from a list.
new_list = list(set(arr))
print(new_list)

# Question 3 : Create a dictionary of 3 students and their marks. Calculate the average marks.
students = {
    "Mahathi" : 90,
    "Aishu" : 85,
    "Priya" : 95
}
total = sum(students.values())
avg = total/len(students)
print(f"Average : {avg}")

# Question 4 : Convert the tuple into a list to be able to change it
x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)
print(x)