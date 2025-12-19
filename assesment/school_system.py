class SchoolManagement:
    """
    Manages student admissions and records for a school.
    """

    def __init__(self):
        self.students = {}
        self.next_student_id = 1001

    def _validate_age(self, age):
        return 5 <= age <= 18

    def _validate_mobile(self, mobile):
        return mobile.isdigit() and len(mobile) == 10

    def new_admission(self):
        name = input("Enter student name: ").strip()

        try:
            age = int(input("Enter student age: "))
        except ValueError:
            print("Age must be a number.")
            return

        if not self._validate_age(age):
            print("Age must be between 5 and 18.")
            return

        try:
            student_class = int(input("Enter class (1–12): "))
        except ValueError:
            print("Class must be a number.")
            return

        if student_class < 1 or student_class > 12:
            print("Class must be between 1 and 12.")
            return

        mobile = input("Enter guardian mobile number: ").strip()
        if not self._validate_mobile(mobile):
            print("Mobile number must be exactly 10 digits.")
            return

        student_id = self.next_student_id
        self.students[student_id] = {
            "name": name,
            "age": age,
            "class": student_class,
            "mobile": mobile
        }
        self.next_student_id += 1

        print(f"\nAdmission successful! Student ID is {student_id}")

    def view_student(self):
        try:
            student_id = int(input("Enter student ID: "))
        except ValueError:
            print("Invalid student ID.")
            return

        student = self.students.get(student_id)
        if not student:
            print("Student record not found.")
            return

        print("\n--- Student Details ---")
        print(f"Name   : {student['name']}")
        print(f"Age    : {student['age']}")
        print(f"Class  : {student['class']}")
        print(f"Mobile : {student['mobile']}")

    def update_student(self):
        try:
            student_id = int(input("Enter student ID to update: "))
        except ValueError:
            print("Invalid student ID.")
            return

        if student_id not in self.students:
            print("Student record not found.")
            return

        print("\n1. Update Mobile Number")
        print("2. Update Class")

        choice = input("Enter choice (1 or 2): ").strip()

        if choice == "1":
            mobile = input("Enter new mobile number: ").strip()
            if self._validate_mobile(mobile):
                self.students[student_id]["mobile"] = mobile
                print("Mobile number updated successfully.")
            else:
                print("Invalid mobile number.")

        elif choice == "2":
            try:
                new_class = int(input("Enter new class (1–12): "))
            except ValueError:
                print("Invalid class.")
                return

            if 1 <= new_class <= 12:
                self.students[student_id]["class"] = new_class
                print("Class updated successfully.")
            else:
                print("Class must be between 1 and 12.")

        else:
            print("Invalid choice.")

    def remove_student(self):
        try:
            student_id = int(input("Enter student ID to remove: "))
        except ValueError:
            print("Invalid student ID.")
            return

        if student_id in self.students:
            del self.students[student_id]
            print("Student record removed successfully.")
        else:
            print("Student record not found.")

    def run_system(self):
        while True:
            print("\n*** School Management System Menu ***")
            print("1. New Admission")
            print("2. View Student Details")
            print("3. Update Student Information")
            print("4. Remove Student Record")
            print("5. Exit")

            choice = input("Enter your choice (1–5): ").strip()

            if choice == "1":
                self.new_admission()
            elif choice == "2":
                self.view_student()
            elif choice == "3":
                self.update_student()
            elif choice == "4":
                self.remove_student()
            elif choice == "5":
                print("Exiting system. Goodbye!")
                break
            else:
                print("Invalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    school = SchoolManagement()
    school.run_system()