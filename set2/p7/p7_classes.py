
# P7: Classes and Objects
# Topics: Classes, Objects, Encapsulation, Getters, and Setters


# Student Class
class Student:

    def __init__(self, student_id, name, course, average):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__average = 0
        self.average = average

    # Getter for the private average attribute
    @property
    def average(self):
        return self.__average

    # Setter with validation
    @average.setter
    def average(self, value):
        if isinstance(value, (int, float)) and 0 <= value <= 100:
            self.__average = float(value)
        else:
            print("Invalid average! Average must be between 0 and 100.")

    # Display student information
    def display_info(self):
        print("\nStudent ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("General Average:", f"{self.average:.2f}")

    # Update student information
    def update_info(self, name, course, average):
        self.name = name
        self.course = course
        self.average = average
        print("Student information updated successfully!")


# Section Class
class Section:

    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    # Add a Student object to the section
    def add_student(self, student):
        self.students.append(student)

    # Display all students in the section
    def display_students(self):
        print("\n===== SECTION:", self.section_name, "=====")

        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.display_info()


# Main Program
def main():

    # Create a Section object
    section = Section("BSIT IV-B")

    # Create three Student objects
    student1 = Student("2026-001", "Juan Dela Cruz", "BSIT IV-B", 92.50)
    student2 = Student("2026-002", "Maria Santos", "BSIT IV-B", 89.75)
    student3 = Student("2026-003", "Pedro Reyes", "BSIT IV-B", 90.00)

    # Add students to the section
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Display all students
    print("===== STUDENT RECORDS =====")
    section.display_students()

    # Update the first student's information
    print("\n===== UPDATE STUDENT =====")
    student1.update_info(
        "Juan Dela Cruz",
        "BSIT IV-B",
        95.50
    )

    # Display all students after updating
    print("\n===== UPDATED STUDENT RECORDS =====")
    section.display_students()


if __name__ == "__main__":
    main()
