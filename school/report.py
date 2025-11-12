from school.data_utils import load_data

def display_students():
    """Display all registered students."""
    students = load_data('students.json')
    if not students:
        print("No students registered yet.")
        return
    print("\n--- Student Records ---")
    for student in students:
        print(f"ID: {student['id']}, Name: {student['name']}, Grade: {student['grade']}")
    print("-----------------------\n")
