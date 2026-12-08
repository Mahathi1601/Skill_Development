# Mini Project : Students Records Manager

# Build a small application that stores multiple students' records in a JSON file

# Expected functionality:
# 1. Add a student.
# 2. Enter name, roll number and marks in three subjects.
# 3. Calculate total and percentage.
# 4. Save the record in students.json.
# 5. Display all saved student records.

import json

def addStudent():
    name = input("Enter student name : ")
    roll = input("Enter roll number : ")
    marks = []
    for i in range(3):
        mark = int(input("Enter marks : "))
        marks.append(mark)
    total = sum(marks)
    percentage = total/3

    student = {
        "name" : name,
        "roll" : roll,
        "marks" : marks,
        "total" : total,
        "percentage": percentage
    }

    try:
        with open("students.json","r") as file:
            students = json.load(file)
    except FileNotFoundError:
        students = []
    except json.JSONDecodeError:
        students = []

    students.append(student)

    with open("students.json","w") as file:
        json.dump(students,file,indent=4)

    print("Student record saved!")

addStudent()