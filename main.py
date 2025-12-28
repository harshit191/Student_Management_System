import csv
import os

FILE_NAME = "students.csv"

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    year = input("Enter Year: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll, name, course, year])

    print("✅ Student Added Successfully")

def view_students():
    if os.stat(FILE_NAME).st_size == 0:
        print("No records found")
        return

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)

def update_student():
    roll = input("Enter Roll No to Update: ")
    rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    updated = False
    for row in rows:
        if row and row[0] == roll:
            row[1] = input("New Name: ")
            row[2] = input("New Course: ")
            row[3] = input("New Year: ")
            updated = True

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print("✅ Updated Successfully" if updated else "❌ Roll No Not Found")

def delete_student():
    roll = input("Enter Roll No to Delete: ")
    rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    new_rows = [row for row in rows if row and row[0] != roll]

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(new_rows)

    print("✅ Student Deleted")

def menu():
    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            break
        else:
            print("Invalid Choice")

menu()
