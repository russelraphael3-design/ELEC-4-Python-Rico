# Full Name: Raphael Russel T. Rico
# Section: IV-BSIT B
# Activity: Set 1 - P1: Student Grade Calculator
# Date: November 22, 2026


def enter_grades():
    grades = []

    num_subjects = int(input("How many subjects? "))

    for i in range(num_subjects):
        while True:
            try:
                grade = float(input(f"Enter grade for subject {i + 1}: "))

                if grade >= 0 and grade <= 100:
                    grades.append(grade)
                    break
                else:
                    print("Invalid grade! Enter a number from 0 to 100.")

            except ValueError:
                print("Invalid input! Please enter a number.")

    return grades


def compute_average(grades):
    return sum(grades) / len(grades)


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)


def get_status(grades):
    average = compute_average(grades)

    if average >= 75:
        return "PASSED"
    else:
        return "FAILED"


def view_results(grades):
    if not grades:
        print("\nNo grades available. Please enter grades first.")
    else:
        print("\n===== STUDENT GRADE RESULTS =====")

        print("Entered Grades:", ", ".join(map(str, grades)))

        print(f"Average Grade: {compute_average(grades):.2f}")
        print(f"Highest Grade: {get_highest(grades)}")
        print(f"Lowest Grade: {get_lowest(grades)}")
        print(f"Status: {get_status(grades)}")
        print("=================================")


def main():
    grades = []

    while True:
        print("\n===== STUDENT GRADE CALCULATOR =====")
        print("1. Enter Grades")
        print("2. View Results")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            grades = enter_grades()
            print("\nGrades successfully entered!")

        elif choice == "2":
            view_results(grades)

        elif choice == "3":
            print("\nThank you for using Student Grade Calculator!")
            break

        else:
            print("\nInvalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
