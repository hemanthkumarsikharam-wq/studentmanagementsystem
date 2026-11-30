import json  
FILE_NAME = "students.json"

def load_students():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_students(students):
    with open(FILE_NAME, "w") as f:
        json.dump(students, f, indent=4)

def add_new_student(roll, name, marks):
    students = load_students()
    students.append({"roll": roll, "name": name, "marks": marks})
    save_students(students)

def display_students(students):
    for student in students:
        if student:
            print(f"Roll: {student['roll']}, Name: {student['name']}, Marks: {student['marks']}")
        else:
            print("No students found.")

def search_student(students, roll):
    for student in students:
        if student['roll'] == roll:
            print(f"Roll: {student['roll']}, Name: {student['name']}, Marks: {student['marks']}")
        else:
            print("Student not found.")

def search_student_by_name(students, name):
    for student in students:
        if student['name'].lower() == name.lower():
            print(f"Roll: {student['roll']}, Name: {student['name']}, Marks: {student['marks']}")
        else:
            print("Student not found.")

def update_student(students, roll, name, marks):
    for student in students:
        if student['roll'] == roll:
            student['name'] = name
            student['marks'] = marks
            save_students(students)
            print("Student updated successfully.")
        else:
            print("Student not found.")
    print("enter valid student details")

def delete_student(students, roll):
    for student in students:
        if student['roll'] == roll:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully.")
        else:
            print("Student not found.")
    print("enter valid roll number")

def delete_student_by_name(students, name):
    for student in students:
        if student['name'].lower() == name.lower():
            students.remove(student)
            save_students(students)
            print("Student deleted successfully.")
        else:
            print("Student not found.")
    print("enter valid student name")

def count_students(students):
    if students:
        print(f"Total number of students: {len(students)}")
    else:
        print("No students found.")
    
def sort_students_by_roll(students):
    if students:
        sorted_students = sorted(students, key=lambda x: int(x['roll']))
        display_students(sorted_students)
    else:
        print("No students found.")

def sort_students_by_name(students):
    if students:
        sorted_students = sorted(students, key=lambda x: x['name'].lower())
        display_students(sorted_students)
    else:
        print("No students found.")

def calculate_average(students):
    if students:
        total_marks = sum(student['marks'] for student in students)
        average = total_marks / len(students)
        print(f"Average marks of students: {average:.2f}")
        return average
    else:
        print("No students found.")
        return 0

def find_topper(students):
    if students:
        topper = max(students, key=lambda x: x['marks'])
        print(f"Topper: Roll: {topper['roll']}, Name: {topper['name']}, Marks: {topper['marks']}")
        return topper
    else:
        print("No students found.")
        return None

def find_lowest_student(students):
    if students:
        lowest_student = min(students, key=lambda x: x['marks'])
        print(f"Lowest Student: Roll: {lowest_student['roll']}, Name: {lowest_student['name']}, Marks: {lowest_student['marks']}")
        return lowest_student
    else:
        print("No students found.")
        return None

def sort_students_by_roll(students):
    if students:
        sorted_students = sorted(students, key=lambda x: int(x['roll']))
        display_students(sorted_students)
    else:
        print("No students found.")