# student_utils.py

# Function 1: Calculate average
def calculate_average(grades):
    if len(grades) == 0:
        return 0

    return sum(grades) / len(grades)


# Function 2: Determine pass or fail
def determine_status(grades):
    average = calculate_average(grades)

    if average >= 75:
        return "PASSED"
    else:
        return "FAILED"


# Function 3: Get highest grade
def get_highest(grades):
    if len(grades) == 0:
        return 0

    return max(grades)


# Function 4: Get lowest grade
def get_lowest(grades):
    if len(grades) == 0:
        return 0

    return min(grades)


# Run this file directly to test the module
if __name__ == "__main__":
    sample_grades = [90, 85, 88, 92]

    print("Average:", calculate_average(sample_grades))
    print("Status:", determine_status(sample_grades))
    print("Highest:", get_highest(sample_grades))
    print("Lowest:", get_lowest(sample_grades))
