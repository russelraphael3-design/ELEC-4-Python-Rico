import student_utils
from student_utils import determine_status
import datetime


# Function to accept grades
def enter_grades():
    grades = []

    while True:
        try:
            num_subjects = int(input("How many subjects? "))

            if num_subjects > 0:
                break
            else:
                print("Please enter at least 1 subject.")

        except ValueError:
            print("Invalid input! Enter a whole number.")

    for i in range(num_subjects):
        while True:
            try:
                grade = float(input(f"Enter grade for subject {i + 1}: "))

                if 0 <= grade <= 100:
                    grades.append(grade)
                    break
                else:
                    print("Grade must be from 0 to 100.")

            except ValueError:
                print("Invalid input! Please enter a number.")

    return grades


# Main program
def main():
    print("===== STUDENT GRADE REPORT =====")

    grades = enter_grades()

    # Using functions from student_utils module
    average = student_utils.calculate_average(grades)
    highest = student_utils.get_highest(grades)
    lowest = student_utils.get_lowest(grades)

    # Using imported function
    status = determine_status(grades)

    # Using built-in datetime module
    report_date = datetime.datetime.now()

    print("\n===== STUDENT GRADE RESULTS =====")
    print("Date Generated:", report_date.strftime("%Y-%m-%d %I:%M %p"))
    print("---------------------------------")
    print(f"Average Grade: {average:.2f}")
    print(f"Highest Grade: {highest}")
    print(f"Lowest Grade: {lowest}")
    print(f"Status: {status}")
    print("---------------------------------")


if __name__ == "__main__":
    main()
