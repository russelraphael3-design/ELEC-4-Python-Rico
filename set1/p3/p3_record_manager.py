# p3_record_manager.py

# Collection of student names
students = []
student_names = set()


# Function 1: Add student
def add_student():
    name = input("Enter student name: ").strip()

    if name == "":
        print("Name cannot be empty!")
        return

    # Check duplicate names regardless of capitalization
    if name.casefold() in student_names:
        print("Student already exists! Duplicate entries are not allowed.")
    else:
        students.append(name)
        student_names.add(name.casefold())
        print(f"{name} has been added successfully!")


# Function 2: Remove student
def remove_student():
    name = input("Enter student name to remove: ").strip()

    if name == "":
        print("Name cannot be empty!")
        return

    for student in students:
        if student.casefold() == name.casefold():
            students.remove(student)
            student_names.remove(student.casefold())
            print(f"{student} has been removed successfully!")
            return

    print("Student not found!")


# Function 3: Search student
def search_student():
    name = input("Enter name to search: ").strip()

    if name == "":
        print("Please enter a name to search.")
        return

    found = False

    print("\n===== SEARCH RESULTS =====")

    for student in students:
        if name.casefold() in student.casefold():
            print(student)
            found = True

    if not found:
        print("No matching student found.")


# Function 4: Display all students
def display_students():
    print("\n===== STUDENT RECORDS =====")

    if len(students) == 0:
        print("No students in the record.")
        return

    sorted_students = sorted(students, key=str.casefold)

    for index, student in enumerate(sorted_students, start=1):
        print(f"{index}. {student}")

    print("---------------------------")
    print(f"Total Students: {len(students)}")


# Function 5: Main menu
def main():
    while True:
        print("\n===== STUDENT RECORD MANAGER =====")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Search Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            remove_student()

        elif choice == "3":
            search_student()

        elif choice == "4":
            display_students()

        elif choice == "5":
            print("\nThank you for using Student Record Manager!")
            break

        else:
            print("Invalid choice! Please select 1-5.")


# Run the program
if __name__ == "__main__":
    main()
