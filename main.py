
import json
import os


# Student Class
class Student:
    def __init__(self, student_id, name, age, course, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def display(self):
        print(
            f"{self.student_id:<12}"
            f"{self.name:<20}"
            f"{self.age:<8}"
            f"{self.course:<20}"
            f"{self.marks:<10.2f}"
        )

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "marks": self.marks
        }


# Student Manager Class
class StudentManager:
    def __init__(self):
        self.students = []
        self.filename = "students.json"
        self.load_students()

    # Save students to JSON file
    def save_students(self):
        try:
            with open(self.filename, "w") as file:
                json.dump(
                    [student.to_dict() for student in self.students],
                    file,
                    indent=4
                )
        except (OSError, TypeError) as e:
            print("Error saving data:", e)

    # Load students from JSON file
    def load_students(self):
        if not os.path.exists(self.filename):
            return

        try:
            with open(self.filename, "r") as file:
                data = json.load(file)

            self.students = [
                Student(
                    item["student_id"],
                    item["name"],
                    item["age"],
                    item["course"],
                    item["marks"]
                )
                for item in data
            ]

        except (OSError, json.JSONDecodeError, KeyError, TypeError) as e:
            print("Error loading student data:", e)

    # Add Student
    def add_student(self):
        print("\n--- Add New Student ---")

        student_id = input("Enter Student ID: ").strip()

        if not student_id:
            print("Student ID cannot be empty.")
            return

        if self.search_by_id(student_id):
            print("Student ID already exists!")
            return

        name = input("Enter Name: ").strip()

        if not name:
            print("Name cannot be empty.")
            return

        try:
            age = int(input("Enter Age: "))

            if age <= 0:
                print("Age must be positive.")
                return

            course = input("Enter Course: ").strip()

            if not course:
                print("Course cannot be empty.")
                return

            marks = float(input("Enter Marks: "))

            if not 0 <= marks <= 100:
                print("Marks must be between 0 and 100.")
                return

            student = Student(
                student_id, name, age, course, marks
            )

            self.students.append(student)
            self.save_students()

            print("Student added successfully!")

        except ValueError:
            print("Invalid input! Enter valid numeric values.")

    # View All Students
    def view_students(self):
        print("\n--- Student Records ---")

        if not self.students:
            print("No student records found.")
            return

        print("-" * 70)
        print(
            f"{'ID':<12}{'Name':<20}"
            f"{'Age':<8}{'Course':<20}{'Marks':<10}"
        )
        print("-" * 70)

        for student in self.students:
            student.display()

        print("-" * 70)

    # Search Student by ID
    def search_by_id(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    # Search Student
    def search_student(self):
        print("\n--- Search Student ---")
        print("1. Search by ID")
        print("2. Search by Name")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            student_id = input("Enter Student ID: ").strip()
            student = self.search_by_id(student_id)

            if student:
                print("\nStudent Found:")
                print(
                    f"ID: {student.student_id}\n"
                    f"Name: {student.name}\n"
                    f"Age: {student.age}\n"
                    f"Course: {student.course}\n"
                    f"Marks: {student.marks}"
                )
            else:
                print("Student not found!")

        elif choice == "2":
            name = input("Enter Student Name: ").strip().lower()

            results = [
                student for student in self.students
                if name in student.name.lower()
            ]

            if results:
                for student in results:
                    student.display()
            else:
                print("Student not found!")

        else:
            print("Invalid choice!")

    # Update Student
    def update_student(self):
        print("\n--- Update Student ---")

        student_id = input("Enter Student ID: ").strip()
        student = self.search_by_id(student_id)

        if not student:
            print("Student not found!")
            return

        print("Leave a field blank to keep its current value.")

        name = input(f"Enter New Name ({student.name}): ").strip()
        age = input(f"Enter New Age ({student.age}): ").strip()
        course = input(
            f"Enter New Course ({student.course}): "
        ).strip()
        marks = input(
            f"Enter New Marks ({student.marks}): "
        ).strip()

        try:
            if name:
                student.name = name

            if age:
                new_age = int(age)
                if new_age <= 0:
                    print("Age must be positive.")
                    return
                student.age = new_age

            if course:
                student.course = course

            if marks:
                new_marks = float(marks)
                if not 0 <= new_marks <= 100:
                    print("Marks must be between 0 and 100.")
                    return
                student.marks = new_marks

            self.save_students()
            print("Student updated successfully!")

        except ValueError:
            print("Invalid input! Update cancelled.")

    # Delete Student
    def delete_student(self):
        print("\n--- Delete Student ---")

        student_id = input("Enter Student ID: ").strip()
        student = self.search_by_id(student_id)

        if not student:
            print("Student not found!")
            return

        confirm = input(
            f"Delete {student.name}? (yes/no): "
        ).strip().lower()

        if confirm == "yes":
            self.students.remove(student)
            self.save_students()
            print("Student deleted successfully!")
        else:
            print("Deletion cancelled.")

    # Sort Students
    def sort_students(self):
        print("\n1. Sort by Name")
        print("2. Sort by Marks")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            self.students.sort(
                key=lambda student: student.name.lower()
            )
            print("Students sorted by name.")

        elif choice == "2":
            self.students.sort(
                key=lambda student: student.marks,
                reverse=True
            )
            print("Students sorted by marks.")

        else:
            print("Invalid choice!")
            return

        self.view_students()

    # Calculate Average Marks
    def calculate_average(self):
        if not self.students:
            print("No records available.")
            return

        average = sum(
            student.marks for student in self.students
        ) / len(self.students)

        print(f"Average Marks: {average:.2f}")

    # Display Top Student
    def top_student(self):
        if not self.students:
            print("No records available.")
            return

        top = max(
            self.students,
            key=lambda student: student.marks
        )

        print("\n--- Top Performing Student ---")
        top.display()


# Main Menu
def main():
    manager = StudentManager()

    while True:
        print("\n===================================")
        print("      STUDENT MANAGEMENT SYSTEM")
        print("===================================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Sort Students")
        print("7. Calculate Average Marks")
        print("8. Display Top Student")
        print("9. Exit")
        print("===================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            manager.add_student()

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            manager.search_student()

        elif choice == "4":
            manager.update_student()

        elif choice == "5":
            manager.delete_student()

        elif choice == "6":
            manager.sort_students()

        elif choice == "7":
            manager.calculate_average()

        elif choice == "8":
            manager.top_student()

        elif choice == "9":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please select 1-9.")


if __name__ == "__main__":
    main()
