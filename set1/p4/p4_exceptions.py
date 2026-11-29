# p4_exceptions.py

# Function 1: Division calculator
def division():
    print("\n===== DIVISION CALCULATOR =====")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        result = num1 / num2

    except ValueError:
        print("Error: Invalid input! Please enter numbers only.")

    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")

    else:
        print(f"Result: {result}")

    finally:
        print("Division operation completed.")


# Function 2: Open and read a file
def open_file():
    print("\n===== OPEN FILE =====")

    filename = input("Enter file name: ")

    try:
        file = open(filename, "r")
        content = file.read()

    except FileNotFoundError:
        print("Error: File not found! Please check the file name.")

    else:
        print("\nFile Contents:")
        print(content)
        file.close()

    finally:
        print("File operation completed.")


# Function 3: Main menu
def main():
    while True:
        print("\n===== SAFE MENU PROGRAM =====")
        print("1. Division")
        print("2. Open File")
        print("3. Exit")

        try:
            choice = int(input("Enter your choice (1-3): "))

        except ValueError:
            print("Invalid menu input! Please enter a number.")
            continue

        else:
            if choice == 1:
                division()

            elif choice == 2:
                open_file()

            elif choice == 3:
                print("\nThank you for using Safe Menu Program!")
                break

            else:
                print("Invalid choice! Please select 1, 2, or 3.")

        finally:
            print("Menu operation finished.")


# Run the program
if __name__ == "__main__":
    main()
