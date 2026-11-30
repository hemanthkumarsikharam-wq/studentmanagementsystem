from student.oprations import (count_students, delete_student_by_name, delete_student_by_name, display_students, load_students,save_students,add_new_student,search_student,search_student_by_name,update_student,delete_student,delete_student_by_name,count_students,calculate_average, find_topper, find_lowest_student, sort_students_by_roll)

from student.valid import (validate_marks, validate_name, validate_roll)

roll = input("Enter Roll Number: ")

name = input("Enter Name: ")

marks = float(input("Enter Marks: "))

if validate_roll(roll) and validate_name(name) and validate_marks(marks):
    add_new_student(roll, name, marks)
    print("Student added successfully.")
else:
    print("Invalid input. Please try again.")

while True:

    print("\nStudent Management System")
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Search Student by Roll Number")
    print("4. Search Student by Name")
    print("5. Update Student Details")
    print("6. Delete Student by Roll Number")
    print("7. Delete Student by Name")
    print("8. Count Total Students")
    print("9. Calculate Average Marks")
    print("10. Find Topper")
    print("11. Find Lowest Scoring Student")
    print("12. Sort Students by Roll Number")
    print("13. Exit")

    choice = input("Enter your choice (1-13): ")

    if choice == "1":

        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))

        if validate_roll(roll) and validate_name(name) and validate_marks(marks):

            add_new_student(roll, name, marks)
            print("Student added successfully.")
        else:

            print("Invalid input. Please try again.")

    elif choice == "2":

        display_students(load_students())

    elif choice == "3":

        roll = input("Enter Roll Number to search: ")
        search_student(load_students(), roll)

    elif choice == "4":

        name = input("Enter Name to search: ")
        search_student_by_name(load_students(), name)

    elif choice == "5":

        roll = input("Enter Roll Number to update: ")
        name = input("Enter New Name: ")
        marks = float(input("Enter New Marks: "))

        if validate_roll(roll) and validate_name(name) and validate_marks(marks):

            update_student(load_students(), roll, name, marks)
        else:

            print("Invalid input. Please try again.")

    elif choice == "6":

        roll = input("Enter Roll Number to delete: ")
        delete_student(load_students(), roll)

    elif choice == "7":

        name = input("Enter Name to delete: ")
        delete_student_by_name(load_students(), name)

    elif choice == "8":

        count_students(load_students())

    elif choice == "9":

        calculate_average(load_students())

    elif choice == "10":

        find_topper(load_students())

    elif choice == "11":

        find_lowest_student(load_students())

    elif choice == "12":

        sort_students_by_roll(load_students())

    elif choice == "13":

        save_students(load_students())
        print("Exiting the program.")
        break

    else:

        print("Invalid choice. Please try again.")