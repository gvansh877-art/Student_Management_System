class Student:
    def __init__(self, student_id, name, age, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print(f"ID: {self.student_id}, Name: {self.name}, Age: {self.age}, Marks: {self.marks}")

class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No student records found.")
        else:
            for student in self.students:
                student.display()

    def search_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                student.display()
                return student
        print("Student not found.")
        return None

    def update_marks(self, student_id, new_marks):
        student = self.search_student(student_id)
        if student:
            student.marks = new_marks
            print("Marks updated successfully!")

    def delete_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                print("Student deleted successfully!")
                return
        print("Student not found.")

    def find_topper(self):
        if not self.students:
            print("No students available.")
            return

        topper = max(self.students, key=lambda s: s.marks)
        print("\nTopper Details:")
        topper.display()

sms = StudentManagementSystem()

while True:
    print("\n----- Student Management System -----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Find Topper")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        sid = int(input("Enter Student ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        marks = float(input("Enter Marks: "))

        student = Student(sid, name, age, marks)
        sms.add_student(student)

    elif choice == 2:
        sms.view_students()

    elif choice == 3:
        sid = int(input("Enter Student ID to search: "))
        sms.search_student(sid)

    elif choice == 4:
        sid = int(input("Enter Student ID: "))
        marks = float(input("Enter New Marks: "))
        sms.update_marks(sid, marks)

    elif choice == 5:
        sid = int(input("Enter Student ID to delete: "))
        sms.delete_student(sid)
    elif choice == 6:
        sms.find_topper()
    elif choice == 7:
        print("Exiting...")
        break
    else:
        print("Invalid Choice!")