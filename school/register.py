from school.data_utils import load_data, save_data

def register_student(student_id, name, grade):
    """Register a new student."""
    students = load_data('students.json')
    new_student = {"id": student_id, "name": name, "grade": grade}
    students.append(new_student)
    save_data('students.json', students)
    print(f"Student {name} registered successfully.")

def remove_student(student_id):
    """Remove a student by ID."""
    students = load_data('students.json')
    updated_students = [s for s in students if s['id'] != student_id]
    save_data('students.json', updated_students)
    print(f"Student ID {student_id} removed.")
