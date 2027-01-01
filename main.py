# making a student management system in which adding 4 options i.e adding student,searching,updating,and deleting
students = []


class Student:
    def __init__(self, student_ID, name, age, marks):
        self.student_ID = student_ID
        self.name = name
        self.age = age
        self.age = age
        self.marks = marks

    def display(self):
        print(self.student_ID)
        print(self.age)
        print(self.name)
        print(self.marks)

    # adding student

    def add_student(self):
        student_ID = int(input("Enter the id number of the student"))

        for student in students:
            if student.student_ID == student_ID:
                print("Invalid id")
                return

        name = input("Enter the name of the student")
        age = int(input("Enter the age of the student"))
        marks = []

        for i in range(3):
            mark = float(input("Enter mark of subject1"))
            marks.append(mark)

        student = Student(student_ID, name, age, marks)
        students.append(student)

    def searching(self):
        student_ID = input("Enter student ID")
        for student in students:
            if student.student_ID == int(student_ID):
                student.display()
                return
        print("Student not found")

    def delete(self):
        student_ID = input("Enter the name")
        for student in students:
            if student.student_ID == int(student_ID):
                students.remove(student)
        print("Student information deleted successfully")
        return

    print("student not found")

    def updating(self):

        student_ID = int(
            input("Enter the ID of student in which you want to do the change")
        )
        for student in students:
            if self.student_ID == student_ID:
                student.name = input("Enter the new name of student")
                student.age = int(input("Enter the new age of student"))
                marks = []
                for i in range(3):
                    mark = int(input("Enter new marks of student"))
                    marks.append(mark)
                print("Data updated successfully")

                return


# main code
print("Welcome to the student management system")

# Create a Student object used to access the menu operations
student_manager = Student(0, "", 0, [])

while True:
    print("The system has following features")
    print("1 Add a new student information")
    print("2 View all student information")
    print("3 Search for a student")
    print("4 Update a student's information")
    print("5 Delete a student's information")
    print("6 Exit")

    choice = int(input("Input your choice"))

    if choice == 1:
        student_manager.add_student()
    elif choice == 2:
        if not students:
            print("No student information found")
        else:
            for student in students:
                student.display()
                print()
    elif choice == 3:
        student_manager.searching()
    elif choice == 4:
        student_manager.updating()
    elif choice == 5:
        student_manager.delete()
    elif choice == 6:
        print("Thank you for using the student management system")
        break
    else:
        print("Invalid choice")
