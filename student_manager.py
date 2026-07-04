import os
import re
import csv

# Custom Exceptions for Input Validation
class StudentRecordManagerError(Exception):
    """Base exception class for Student Record Manager"""
    pass

class InvalidNameError(StudentRecordManagerError):
    """Raised when name is empty or contains invalid characters"""
    pass

class InvalidAgeError(StudentRecordManagerError):
    """Raised when age is empty, non-numeric, or outside valid range"""
    pass

class InvalidDepartmentError(StudentRecordManagerError):
    """Raised when department is empty or contains invalid characters"""
    pass

class InvalidRollError(StudentRecordManagerError):
    """Raised when roll number is empty, invalid, or duplicate"""
    pass

class InvalidEmailError(StudentRecordManagerError):
    """Raised when email is empty or fails regex validation"""
    pass

# File paths
CSV_FILE_PATH = 'students.csv'
TXT_FILE_PATH = 'students.txt'

# Regex for Email Validation
EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")

# ANSI Color codes for premium terminal UI styling
COLOR_HEADER = '\033[95m'
COLOR_BLUE = '\033[94m'
COLOR_CYAN = '\033[96m'
COLOR_SUCCESS = '\033[92m'
COLOR_WARNING = '\033[93m'
COLOR_ERROR = '\033[91m'
COLOR_BOLD = '\033[1m'
COLOR_RESET = '\033[0m'

def print_styled(text, style_code):
    print(f"{style_code}{text}{COLOR_RESET}")

def load_students():
    """Load students from the CSV file. If it doesn't exist, return empty list."""
    students = []
    if os.path.exists(CSV_FILE_PATH):
        try:
            with open(CSV_FILE_PATH, mode='r', newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    students.append({
                        'roll': row['roll'].strip(),
                        'name': row['name'].strip(),
                        'age': int(row['age'].strip()),
                        'department': row['department'].strip(),
                        'email': row['email'].strip()
                    })
        except Exception as e:
            print_styled(f"Error loading students from CSV: {e}", COLOR_WARNING)
    return students

def save_to_csv(students):
    """Save students to Excel-compatible CSV file."""
    try:
        with open(CSV_FILE_PATH, mode='w', newline='', encoding='utf-8') as f:
            fieldnames = ['roll', 'name', 'age', 'department', 'email']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for student in students:
                writer.writerow(student)
        print_styled(f"Successfully saved to Excel CSV file: {os.path.abspath(CSV_FILE_PATH)}", COLOR_SUCCESS)
    except Exception as e:
        print_styled(f"Error writing to CSV: {e}", COLOR_ERROR)

def save_to_txt(students):
    """Save students to Notepad-compatible TXT file."""
    try:
        with open(TXT_FILE_PATH, mode='w', encoding='utf-8') as f:
            f.write("=== STUDENT RECORD SYSTEM ===\n")
            f.write(f"Total Students: {len(students)}\n")
            f.write("-" * 80 + "\n")
            f.write(f"{'Roll No':<12} | {'Name':<20} | {'Age':<5} | {'Department':<15} | {'Email':<25}\n")
            f.write("-" * 80 + "\n")
            for student in students:
                f.write(f"{student['roll']:<12} | {student['name']:<20} | {str(student['age']):<5} | {student['department']:<15} | {student['email']:<25}\n")
            f.write("-" * 80 + "\n")
        print_styled(f"Successfully saved to Notepad TXT file: {os.path.abspath(TXT_FILE_PATH)}", COLOR_SUCCESS)
    except Exception as e:
        print_styled(f"Error writing to TXT: {e}", COLOR_ERROR)

def validate_roll(roll, students):
    roll = roll.strip()
    if not roll:
        raise InvalidRollError("Roll number cannot be empty.")
    if not roll.isalnum():
        raise InvalidRollError("Roll number must contain only alphanumeric characters (no spaces or special symbols).")
    for s in students:
        if s['roll'].lower() == roll.lower():
            raise InvalidRollError(f"Duplicate Roll Number: A student with Roll Number '{roll}' already exists.")
    return roll

def validate_name(name):
    name = name.strip()
    if not name:
        raise InvalidNameError("Name cannot be empty.")
    if not all(x.isalpha() or x.isspace() for x in name):
        raise InvalidNameError("Name must contain only alphabetic characters and spaces.")
    if len(name) < 2:
        raise InvalidNameError("Name must be at least 2 characters long.")
    return name

def validate_age(age_str):
    age_str = age_str.strip()
    if not age_str:
        raise InvalidAgeError("Age cannot be empty.")
    try:
        age = int(age_str)
    except ValueError:
        raise InvalidAgeError("Age must be a valid integer.")
    if age < 5 or age > 100:
        raise InvalidAgeError("Age must be a reasonable value between 5 and 100.")
    return age

def validate_department(department):
    department = department.strip()
    if not department:
        raise InvalidDepartmentError("Department cannot be empty.")
    if not all(x.isalpha() or x.isspace() or x == '-' for x in department):
        raise InvalidDepartmentError("Department name must contain only letters, spaces, or hyphens.")
    if len(department) < 2:
        raise InvalidDepartmentError("Department must be at least 2 characters long.")
    return department

def validate_email(email):
    email = email.strip()
    if not email:
        raise InvalidEmailError("Email address cannot be empty.")
    if not EMAIL_REGEX.match(email):
        raise InvalidEmailError("Invalid email format (e.g. name@domain.com).")
    return email

def display_menu():
    print()
    print_styled("=" * 50, COLOR_HEADER)
    print_styled(f" {COLOR_BOLD}ACADEMIC REGISTRY - STUDENT RECORD MANAGER{COLOR_RESET}", COLOR_HEADER)
    print_styled("=" * 50, COLOR_HEADER)
    print(" 1. Add Student Record")
    print(" 2. View All Student Records")
    print(" 3. Save Records to File (CSV / TXT)")
    print(" 4. Exit")
    print_styled("-" * 50, COLOR_HEADER)

def view_records(students):
    if not students:
        print_styled("\n[Info] No student records registered yet.", COLOR_WARNING)
        return

    print()
    print_styled("=" * 86, COLOR_BOLD + COLOR_CYAN)
    print_styled(f"| {'Roll No':<12} | {'Name':<20} | {'Age':<5} | {'Department':<15} | {'Email':<25} |", COLOR_BOLD + COLOR_CYAN)
    print_styled("=" * 86, COLOR_BOLD + COLOR_CYAN)
    for s in students:
        print(f"| {s['roll']:<12} | {s['name']:<20} | {s['age']:<5} | {s['department']:<15} | {s['email']:<25} |")
    print_styled("-" * 86, COLOR_CYAN)
    print_styled(f"Total Records: {len(students)}", COLOR_BOLD + COLOR_SUCCESS)

def add_student_flow(students):
    print()
    print_styled("--- ENTER NEW STUDENT DETAILS ---", COLOR_BOLD + COLOR_BLUE)
    
    try:
        # Prompt and validate Roll Number
        raw_roll = input("Enter Roll Number: ")
        roll = validate_roll(raw_roll, students)

        # Prompt and validate Name
        raw_name = input("Enter Full Name: ")
        name = validate_name(raw_name)

        # Prompt and validate Age
        raw_age = input("Enter Age: ")
        age = validate_age(raw_age)

        # Prompt and validate Department
        raw_dept = input("Enter Department: ")
        department = validate_department(raw_dept)

        # Prompt and validate Email
        raw_email = input("Enter Email Address: ")
        email = validate_email(raw_email)

        # All fields are valid, add to list
        new_student = {
            'roll': roll,
            'name': name,
            'age': age,
            'department': department,
            'email': email
        }
        students.append(new_student)
        print_styled(f"\n[Success] Student record for {name} ({roll}) added to memory.", COLOR_SUCCESS)

        # Automatically autosave to local files
        save_to_csv(students)
        save_to_txt(students)

    except StudentRecordManagerError as e:
        print()
        print_styled("=" * 50, COLOR_ERROR)
        print_styled(f" {COLOR_BOLD}INPUT VALIDATION EXCEPTION TRIGGERED{COLOR_RESET}", COLOR_ERROR)
        print_styled(f" Exception Type: {e.__class__.__name__}", COLOR_ERROR)
        print_styled(f" Error Message:  {str(e)}", COLOR_ERROR)
        print_styled("=" * 50, COLOR_ERROR)
        print_styled("Registration failed. Please try again with valid inputs.", COLOR_WARNING)

def save_flow(students):
    if not students:
        print_styled("\n[Warning] No records in memory to save.", COLOR_WARNING)
        return

    print()
    print_styled("--- SAVE PERSISTENCE MENU ---", COLOR_BOLD + COLOR_BLUE)
    print(" 1. Save to Excel-compatible CSV file (students.csv)")
    print(" 2. Save to Notepad-compatible TXT file (students.txt)")
    print(" 3. Save to Both Formats")
    choice = input("Select format option (1-3): ").strip()

    if choice == '1':
        save_to_csv(students)
    elif choice == '2':
        save_to_txt(students)
    elif choice == '3':
        save_to_csv(students)
        save_to_txt(students)
    else:
        print_styled("Invalid choice. Returning to main menu.", COLOR_ERROR)

def main():
    # Load existing students from storage
    students = load_students()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()

        if choice == '1':
            add_student_flow(students)
        elif choice == '2':
            view_records(students)
        elif choice == '3':
            save_flow(students)
        elif choice == '4':
            print_styled("\nExiting Student Record Manager. Goodbye!", COLOR_BOLD + COLOR_SUCCESS)
            break
        else:
            print_styled("\nInvalid menu option. Please select 1, 2, 3, or 4.", COLOR_ERROR)

if __name__ == '__main__':
    main()
