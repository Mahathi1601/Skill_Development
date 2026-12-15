import json

def calTotal(marks):
    return sum(marks)
    
def calPercentage(total):
    return total/5

def calGrade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else :
        return "F"

def checkResult(marks):
    for mark in marks:
        if mark < 35:
            return "FAIL"
    return "PASS"

def saveStudent(student):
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

    print("\nStudent record saved successfully!")

def viewStudents():
    try:
        with open("students.json","r") as file:
            students= json.load(file)
        if len(students)==0:
            print("No student records found.")
            return 
        for student in students:
            print("\n-------------------------")
            print("Name:", student["name"])
            print("Roll Number:", student["roll"])
            print("Marks:", student["marks"])
            print("Total:", student["total"])
            print("Percentage:", student["percentage"])
            print("Grade:", student["grade"])
            print("Result:", student["result"])
    except (FileNotFoundError,json.JSONDecodeError):
        print("No Student records found.")

while True:
    print("\n===== STUDENT PERFORMANCE ANALYZER =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")
    choice = input("Enter your choice : ")
    if choice == "1":
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")
        subjects = ["Python", "Java", "Maths", "DBMS", "AI"]
        marks = []
        print("\nEnter marks:")
        for subject in subjects:
            while True:
                mark = input(subject + ": ")
                try:
                    mark = int(mark)
                    if mark < 0 or mark > 100:
                        print("Marks must be between 0 and 100.")
                    else:
                        marks.append(mark)
                        break
                except ValueError:
                    print("Please enter a valid number")

        total = calTotal(marks)
        percentage = calPercentage(total)
        grade = calGrade(percentage)
        result = checkResult(marks)

        print("\nTotal:", total)
        print("Percentage:", percentage, "%")
        print("Grade:", grade)
        print("Result:", result)

        student = {
            "name": name,
            "roll": roll,
            "marks": marks,
            "total": total,
            "percentage": percentage,
            "grade": grade,
            "result": result
        }

        saveStudent(student)
    elif choice == "2":
        viewStudents()
    elif choice =="3":
        print("Thank you for using Student Performance Analyzer!")
        break
    else:
        print("Invalide choice. Try again")

