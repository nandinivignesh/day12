import os
from school.register import register_student
from school.report import display_students
from school.assign import assign_subject_to_student

# Ensure data directory exists
os.makedirs('data', exist_ok=True)

def main():
    print("Welcome to the School Management System")

    # Register some students
    register_student(1, "Alice Smith", "10A")
    register_student(2, "Bob Johnson", "11B")

    # Assign a subject
    assign_subject_to_student(1, "Mathematics")

    # Display students
    display_students()

if __name__ == "__main__":
    main()
