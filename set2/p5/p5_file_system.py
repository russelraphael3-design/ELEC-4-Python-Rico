
# P5: Student Information File System
# Topics: File Reading, Writing, Appending, and Exception Handling

FILE_NAME = "students.txt"


# Load existing student records from the file
def load_records():
    students = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    student = {
                        "id": data[0],
                        "name": data[1],
                        "course": data[2],
                        "average": float(data[3])
                    }
                    students.append(student)

    except FileNotFoundError:
        pass

    except ValueError:
        print("Warning: An invalid record was found in the file.")

    return students


# Save all student records to the file
def save_records(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )


# Add a new student record
def add_student(students):
    print("\n--- ADD STUDENT ---")

    student_id = input("Student ID: ").strip()

    if not student_id:
        print("Student ID is required!")
        return

    if any(student["id"] == student_id for student in students):
        print("Student ID already exists!")
        return

    name = input("Full Name: ").strip()
    course = input("Course/Section: ").strip()

    if not name or not course:
        print("All fields are required!")
        return

    try:
        average = float(input("General Average: "))

        if not 0 <= average <= 100:
            print("Average must be between 0 and 100!")
            return

        student = {
            "id": student_id,
            "name": name,
            "course": course,
            "average": average
        }

        # Append the new student record to the file
        with open(FILE_NAME, "a") as file:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )

        students.append(student)

        print("Student record added successfully!")

    except ValueError:
        print("Invalid input! Please enter a numeric average.")


# Display all student records
def display_students(students):
    print("\n--- STUDENT RECORDS ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print(f"\nStudent ID: {student['id']}")
        print(f"Full Name: {student['name']}")
        print(f"Course/Section: {student['course']}")
        print(f"General Average: {student['average']:.2f}")


# Search for a student using their ID
def search_student(students):
    print("\n--- SEARCH STUDENT ---")

    student_id = input("Enter Student ID: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print(f"Student ID: {student['id']}")
            print(f"Full Name: {student['name']}")
            print(f"Course/Section: {student['course']}")
            print(f"General Average: {student['average']:.2f}")
            return

    print("Student not found.")


# Update an existing student record
def update_student(students):
    print("\n--- UPDATE STUDENT ---")

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:

            print("Leave a field blank to keep its current value.")

            name = input("New Full Name: ").strip()
            course = input("New Course/Section: ").strip()
            average_input = input("New General Average: ").strip()

            try:
                if average_input:
                    average = float(average_input)

                    if not 0 <= average <= 100:
                        print("Average must be between 0 and 100!")
                        return

                    student["average"] = average

                if name:
                    student["name"] = name

                if course:
                    student["course"] = course

                save_records(students)

                print("Student record updated successfully!")

            except ValueError:
                print("Invalid input! Please enter a numeric average.")

            return

    print("Student not found.")


# Main program
def main():
    students = load_records()

    while True:
        print("\n===== STUDENT INFORMATION SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            print("Thank you for using the Student Information System!")
            break

        else:
            print("Invalid choice! Please select from 1 to 5.")


if __name__ == "__main__":
    main()
