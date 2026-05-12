students = []

# Add student
def add_student():
    id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")
    marks = input("Enter Marks: ")
    STATUS = input("enter marital status")

    student = {
        "ID": id,
        "Name": name,
        "Age": age,
        "Course": course,
        "Marks": marks,
        "MARITAL STATUS" : STATUS
    }

    students.append(student)
    print("Student Added Successfully")

# View students
def view_students():
    if len(students) == 0:
        print("No student records found")
    else:
        for s in students:
            print(s)

# Search student
def search_student():
    sid = input("Enter Student ID to Search: ")

    for s in students:
        if s["ID"] == sid:
            print("Student Found")
            print(s)
            return

    print("Student Not Found")

# Update student
def update_student():
    sid = input("Enter Student ID to Update: ")

    for s in students:
        if s["ID"] == sid:
            s["Name"] = input("Enter New Name: ")
            s["Age"] = input("Enter New Age: ")
            s["Course"] = input("Enter New Course: ")
            s["Marks"] = input("Enter New Marks: ")

            print("Student Updated Successfully")
            return

    print("Student Not Found")

# Delete student
def delete_student():
    sid = input("Enter Student ID to Delete: ")

    for s in students:
        if s["ID"] == sid:
            students.remove(s)
            print("Student Deleted Successfully")
            return

    print("Student Not Found")

# average_student
def average_student():
    if len(students) == 0:
        print("No records found")
        return

    total = 0

    for s in students:
        total += int(s["Marks"])

    avg = total / len(students)

    print("Average Marks:", avg)


# Main menu
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. average_student")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    if choice == '1':
        add_student()

    elif choice == '2':
        view_students()

    elif choice == '3':
        search_student()

    elif choice == '4':
        update_student()

    elif choice == '5':
        delete_student()

    elif choice == '6':
        average_student()    

    elif choice == '7':
        print("Program Exited")
        break

    else:
        print("Invalid Choice")
