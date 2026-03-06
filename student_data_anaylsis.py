import numpy as np
import matplotlib.pyplot as plt

class StudentData:
    def __init__(self):
        self.students = []

    def enter_students(self):
        print("Student Data Management System. Enter 'exit' at any time to stop and view results.\n")
        while True:
            name = input("Enter student name: ")
            if name.lower() == "exit":
                break

            roll_no = input("Enter roll number: ")
            if roll_no.lower() == "exit":
                break

            subjects_input = input("Enter subjects (comma separated): ")
            if subjects_input.lower() == "exit":
                break
            subjects = [s.strip() for s in subjects_input.split(',')]

            marks_input = input("Enter marks (comma separated): ")
            if marks_input.lower() == "exit":
                break
            try:
                marks = list(map(int, marks_input.split(',')))
            except ValueError:
                print("Marks must be numbers. Try again.\n")
                continue

            if len(subjects) != len(marks):
                print("Number of subjects and marks do not match. Re-enter student.\n")
                continue

            total, avg, max_mark, min_mark = self.cal_results(marks)
            grade_letter = self.grade(avg)

            self.students.append({
                'name': name,
                'roll_no': roll_no,
                'subjects': subjects,
                'marks': marks,
                'total_marks': total,
                'average_marks': avg,
                'max_marks': max_mark,
                'min_marks': min_mark,
                'grade': grade_letter
            })

            print("Data entered successfully.\n")

    def cal_results(self, marks):
        total = sum(marks)
        avg = np.mean(marks)
        max_mark = max(marks)
        min_mark = min(marks)
        return total, avg, max_mark, min_mark

    def grade(self, avg):
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'

    def display(self):
        print("\n|||||| Student Reports ||||||\n")
        if not self.students:
            print("No student data available.")
            return

        for student in self.students:
            print(f"Name: {student['name']}")
            print(f"Roll Number: {student['roll_no']}")
            print("Subjects and marks:")
            for sub, mark in zip(student['subjects'], student['marks']):
                print(f"  {sub}: {mark}")
            print(
                f"Total Marks: {student['total_marks']}",
                f"Average: {student['average_marks']:.2f}",
                f"Grade: {student['grade']}",
                f"Max Marks: {student['max_marks']}",
                f"Min Marks: {student['min_marks']}",
                sep='\n'
            )
            print("-"*40)

s = StudentData()
s.enter_students()  # enter multiple students
s.display()         # show all reports
names = [student['name'] for student in s.students]
total_marks = [student['total_marks'] for student in s.students]
plt.bar(names, total_marks, color = "#C86F9D",width=0.2, label='Total Marks')
plt.xlabel("student names")
plt.ylabel("Total marks")
plt.title("Student Total Marks Analysis")
plt.show()