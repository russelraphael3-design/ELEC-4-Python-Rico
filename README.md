# ELEC 4 – Python Programming Activities

**Student Name:** Raphael Russel T. Rico  
**Section:** IV-BSIT B  
**Activity:** Set 1 (p1-p4) – Python Programming Activities  

## Project Overview

This repository contains my Python programming activities for ELEC 4. These activities demonstrate fundamental Python programming concepts, including functions, lists, sets, modules, date and time handling, file operations, and exception handling.

Each activity focuses on applying Python concepts through simple, interactive programs.

## Activities Included

### P1 – Student Grade Calculator

**File:** `set1/p1/p1_grade_calculator.py`

A menu-driven program that allows users to enter student grades and view their computed results.

**Features:**
- Enter grades for multiple subjects.
- Validate grades within the range of 0–100.
- Calculate the average grade.
- Determine the highest and lowest grades.
- Identify whether the student PASSED or FAILED.
- Display the results through a menu.

**Passing Grade:** 75

**Screenshots:**

![P1 Grade Passed](set1/p1/screenshots/p1_grade_passed.png)

![P1 Grade Failed](set1/p1/screenshots/p1_grade_failed.png)

### P2 – Student Grade Report Using Custom Modules

**Files:**
- `set1/p2/p2_main.py`
- `set1/p2/student_utils.py`

A student grade reporting program that demonstrates the use of custom Python modules by separating the main program from its utility functions.

**Features:**
- Accept grades for multiple subjects.
- Validate the number of subjects and grade inputs.
- Calculate the average grade.
- Determine the highest and lowest grades.
- Determine the student's passing status.
- Display the current report date and time.
- Import and use functions from a custom module.
- Include a sample test for the utility module.

**Functions in `student_utils.py`:**
- `calculate_average(grades)`
- `determine_status(grades)`
- `get_highest(grades)`
- `get_lowest(grades)`

**Screenshots:**

![P2 Main and Student Utilities](set1/p2/screenshots/p2_main&student_util.png)

### P3 – Student Record Manager

**File:** `set1/p3/p3_record_manager.py`

A student record management program that uses Python Lists and Sets to store, organize, and manage student names.

**Features:**
- Add student records.
- Prevent duplicate student names regardless of capitalization.
- Remove existing student records.
- Search students using full or partial names.
- Display all student records alphabetically.
- Display the total number of students.
- Handle empty inputs and invalid menu selections.

**Python Concepts Used:**
- Lists
- Sets
- Functions
- Loops and conditional statements
- String methods such as `strip()` and `casefold()`
- `enumerate()` and `sorted()`

**Screenshot:**

![P3 Student Record Manager](set1/p3/screenshots/p3_record_manager.png)

### P4 – Safe Menu Program

**Files:**
- `set1/p4/p4_exceptions.py`
- `set1/p4/student.txt`

A menu-driven program that demonstrates Python exception handling through division operations and text file reading.

**Features:**
- Perform division using two numbers.
- Handle invalid numeric input.
- Prevent division by zero.
- Open and read a text file.
- Handle missing files.
- Display appropriate error messages.
- Use `try`, `except`, `else`, and `finally` blocks.

**Sample Contents of `student.txt`:**

```text
Raphael
Joshua
Daniel
Maria
```

**Screenshots:**

![P4 Division by Zero](set1/p4/screenshots/p4_exception_division_by_zero.png)

![P4 Missing File](set1/p4/screenshots/p4_exception_missing_file.png)

![P4 Invalid Number](set1/p4/screenshots/p4_exceptions_invalid_number.png)

## Technologies Used

- **Programming Language:** Python
- **Code Editor:** Visual Studio Code
- **Version Control:** Git
- **Repository Hosting:** GitHub

## Requirements

- Python 3 installed on your computer.
- A code editor or terminal.
- Git (optional, for cloning the repository).

## How to Run the Programs

1. Clone the repository:

   ```bash
   git clone https://github.com/russelraphael3-design/ELEC-4-Python-Rico.git
   ```

2. Navigate to the repository folder:

   ```bash
   cd ELEC-4-Python-Rico
   ```

3. Run the desired Python activity.

   **P1:**
   ```bash
   python set1/p1/p1_grade_calculator.py
   ```

   **P2:**
   ```bash
   python set1/p2/p2_main.py
   ```

   **P3:**
   ```bash
   python set1/p3/p3_record_manager.py
   ```

   **P4:**
   ```bash
   python set1/p4/p4_exceptions.py
   ```

   Make sure `student.txt` is in the same working directory when testing the file-reading feature of P4.

## Repository Structure

```text
ELEC-4-Python-Rico/
│
├── set1/
│   ├── p1/
│   │   ├── screenshots/
│   │   │   ├── p1_grade_failed.png
│   │   │   └── p1_grade_passed.png
│   │   └── p1_grade_calculator.py
│   │
│   ├── p2/
│   │   ├── screenshots/
│   │   │   └── p2_main&student_util.png
│   │   ├── p2_main.py
│   │   └── student_utils.py
│   │
│   ├── p3/
│   │   ├── screenshots/
│   │   │   └── p3_record_manager.png
│   │   └── p3_record_manager.py
│   │
│   └── p4/
│       ├── screenshots/
│       │   ├── p4_exception_division_by_zero.png
│       │   ├── p4_exception_missing_file.png
│       │   └── p4_exceptions_invalid_number.png
│       ├── p4_exceptions.py
│       └── student.txt
│
├── .gitignore
└── README.md
```

## Documentation and Evidence

Screenshots of the program outputs are included in each activity folder to demonstrate the execution and functionality of the programs.

Each Python file contains its corresponding implementation, while supporting files such as `student_utils.py` and `student.txt` are included where needed.

## Learning Outcomes

Through these activities, I practiced and developed my understanding of:

- Python functions and modular programming.
- Lists and Sets for data management.
- Input validation and conditional statements.
- Loops and menu-driven programs.
- Importing and using custom modules.
- Date and time handling.
- File reading operations.
- Exception handling and error management.
- Git and GitHub for version control.

---


# SET 2 – Advanced Python Concepts

This section contains the activities for Set 2 of ELEC 4 – Python Programming. These activities demonstrate file handling, recursion, object-oriented programming, inheritance, and polymorphism using Python.

## Project Folder Structure

```text
ELEC-4-Python-Rico/
│
├── README.md
├── .gitignore
│
├── set1/
│   ├── p1/
│   ├── p2/
│   ├── p3/
│   └── p4/
│
└── set2/
    ├── p5/
    │   ├── p5_file_system.py
    │   ├── students.txt
    │   └── screenshots/
    │
    ├── p6/
    │   ├── p6_recursion.py
    │   └── screenshots/
    │
    ├── p7/
    │   ├── p7_classes.py
    │   └── screenshots/
    │
    └── p8/
        ├── p8_inheritance.py
        └── screenshots/
```

## P5 – Student Information File System

**Topics:** File Reading, Writing, Appending, and Exception Handling

A menu-driven student information system that allows users to add, display, search, and update student records. It uses text file handling to save student information and retrieve existing records even after the program is closed and reopened.

**Files:**
- `p5_file_system.py` – Main Python program
- `students.txt` – Stores student records
- `screenshots/` – Contains screenshots of program execution

## P6 – Recursion Toolkit

**Topics:** Recursion and Recursive Functions

A menu-driven program that demonstrates four recursive functions: factorial, Fibonacci sequence, sum of numbers, and recursive search. Each function uses base cases and recursive calls to solve problems.

**Files:**
- `p6_recursion.py` – Main Python program
- `screenshots/` – Contains screenshots of program execution

## P7 – Classes and Objects

**Topics:** Classes, Objects, Encapsulation, Getters, and Setters

A student and section management program that demonstrates object-oriented programming. It uses a Student class to create and manage student objects, including displaying and updating student information. It also implements a private attribute with a validated getter and setter, while the Section class manages multiple Student objects.

**Files:**
- `p7_classes.py` – Main Python program
- `screenshots/` – Contains screenshots of program execution

## P8 – Inheritance and Polymorphism

**Topics:** Inheritance, Parent and Child Classes, `super()`, and Method Overriding

A program that demonstrates inheritance through a Person parent class and Student and Teacher child classes. It uses `super()` to initialize inherited attributes and method overriding to provide different implementations of the `introduce()` method. Polymorphism is demonstrated by calling the same method on different objects.

**Files:**
- `p8_inheritance.py` – Main Python program
- `screenshots/` – Contains screenshots of program execution

---

**Technologies Used:**
- Python
- Visual Studio Code
- PowerShell


**Submitted by:**  
Raphael Russel T. Rico  
IV-BSIT B