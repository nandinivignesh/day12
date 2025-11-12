from school.data_utils import load_data, save_data

def assign_subject_to_student(student_id, subject_name):
    """Assign a subject to a student."""
    students = load_data('students.json')
    for student in students:
        if student['id'] == student_id:
            if 'subjects' not in student:
                student['subjects'] = []
            if subject_name not in student['subjects']:
                student['subjects'].append(subject_name)
                save_data('students.json', students)
                print(f"Subject {subject_name} assigned to student {student_id}.")
                return
            else:
                print(f"Subject {subject_name} already assigned to student {student_id}.")
                return
    print(f"Student ID {student_id} not found.")
