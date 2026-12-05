def factorial(n):
    # Base case
    if n == 0 or n == 1:
        return 1

    # Recursive call
    return n * factorial(n - 1)


# 2. Fibonacci using Recursion
def fibonacci(n):
    # Base cases
    if n <= 0:
        return []
    if n == 1:
        return [0]
    if n == 2:
        return [0, 1]

    # Recursive call
    sequence = fibonacci(n - 1)
    sequence.append(sequence[-1] + sequence[-2])

    return sequence


# 3. Sum of Numbers using Recursion
def sum_numbers(n):
    # Base case
    if n == 0:
        return 0

    # Recursive call
    return n + sum_numbers(n - 1)


# 4. Recursive Search
def recursive_search(numbers, target, index=0):
    # Base case: target is not found
    if index >= len(numbers):
        return -1

    # Base case: target is found
    if numbers[index] == target:
        return index

    # Recursive call
    return recursive_search(numbers, target, index + 1)


# Main Menu
def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci Sequence")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            try:
                number = int(input("Enter a non-negative number: "))

                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Factorial:", factorial(number))

            except ValueError:
                print("Invalid input! Please enter an integer.")

        elif choice == "2":
            try:
                number = int(input("Enter the number of terms: "))

                if number <= 0:
                    print("Please enter a positive number.")
                else:
                    print("Fibonacci Sequence:", fibonacci(number))

            except ValueError:
                print("Invalid input! Please enter an integer.")

        elif choice == "3":
            try:
                number = int(input("Enter a positive number: "))

                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Sum:", sum_numbers(number))

            except ValueError:
                print("Invalid input! Please enter an integer.")

        elif choice == "4":
            numbers = [10, 20, 30, 40, 50]

            print("\nAvailable List:", numbers)

            try:
                target = int(input("Enter the number to search: "))

                result = recursive_search(numbers, target)

                if result != -1:
                    print("Number found at index:", result)
                else:
                    print("Number not found.")

            except ValueError:
                print("Invalid input! Please enter an integer.")

        elif choice == "5":
            print("Thank you for using the Recursion Toolkit!")
            break

        else:
            print("Invalid choice! Please select from 1 to 5.")


if __name__ == "__main__":
    main()
