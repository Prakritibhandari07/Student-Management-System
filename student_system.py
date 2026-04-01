import json
import os

# Student Class
class Student:
    def __init__(self, student_id, name, grade):
        self.id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "grade": self.grade
        }


# Manager Class
class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = self.load_students()

    def load_students(self):
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, "r") as file:
            return json.load(file)

    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump(self.students, file, indent=4)

    def is_unique_id(self, student_id):
        return all(student["id"] != student_id for student in self.students)

    def add_student(self):
        student_id = input("Enter ID: ")
        if not self.is_unique_id(student_id):
            print("❌ ID already exists!")
            return

        name = input("Enter Name: ")
        grade = input("Enter Grade: ")

        student = Student(student_id, name, grade)
        self.students.append(student.to_dict())
        self.save_students()
        print("✅ Student added successfully!")

    def list_students(self):
        if not self.students:
            print("No records found.")
            return

        print("\n--- Student List ---")
        for s in self.students:
            print(f"ID: {s['id']} | Name: {s['name']} | Grade: {s['grade']}")

    def delete_student(self):
        student_id = input("Enter ID to delete: ")
        for s in self.students:
            if s["id"] == student_id:
                self.students.remove(s)
                self.save_students()
                print("✅ Student deleted.")
                return
        print("Student not found.")

    def update_student(self):
        student_id = input("Enter ID to update: ")
        for s in self.students:
            if s["id"] == student_id:
                s["name"] = input("Enter new name: ")
                s["grade"] = input("Enter new grade: ")
                self.save_students()
                print("✅ Student updated.")
                return
        print("❌ Student not found.")


# CLI Menu
def main():
    manager = StudentManager()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. List Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.list_students()
        elif choice == "3":
            manager.update_student()
        elif choice == "4":
            manager.delete_student()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()