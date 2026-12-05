
# P8: Inheritance and Polymorphism
# Topics: Parent Class, Child Classes, super(), and Method Overriding


# Parent Class
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hello! My name is", self.name)
        print("I am", self.age, "years old.")


# Student Child Class
class Student(Person):

    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Override the introduce() method
    def introduce(self):
        print("\n===== STUDENT INTRODUCTION =====")
        print("Hello! I am", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)
        print("Course:", self.course)


# Teacher Child Class
class Teacher(Person):

    def __init__(self, name, age, subject, department):
        super().__init__(name, age)
        self.subject = subject
        self.department = department

    # Override the introduce() method
    def introduce(self):
        print("\n===== TEACHER INTRODUCTION =====")
        print("Hello! I am", self.name)
        print("Age:", self.age)
        print("Subject:", self.subject)
        print("Department:", self.department)


# Main Program
def main():

    # Create objects from different classes
    people = [
        Student("Juan Dela Cruz", 20, "2026-001", "BSIT"),
        Student("Maria Santos", 21, "2026-002", "BSCS"),
        Teacher("Mr. John Reyes", 35, "Programming", "Information Technology")
    ]

    print("===== PERSON INTRODUCTION SYSTEM =====")

    # Polymorphism: calling the same method on different objects
    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()

