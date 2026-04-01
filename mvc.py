# Model
class StudentModel:
    def __init__(self, name, attendance, marks):
        self.name = name
        self.attendance = attendance
        self.marks = marks

    def get_name(self):
        return self.name

    def get_attendance(self):
        return self.attendance

    def get_marks(self):
        return self.marks

    def set_attendance(self, attendance):
        self.attendance = attendance

    def set_marks(self, marks):
        self.marks = marks


# View
class StudentView:
    def display_student(self, name, attendance, marks):
        print("Student Name:", name)
        print("Attendance:", attendance)
        print("Marks:", marks)


# Controller
class StudentController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def set_attendance(self, attendance):
        self.model.set_attendance(attendance)

    def set_marks(self, marks):
        self.model.set_marks(marks)

    def update_view(self):
        self.view.display_student(
            self.model.get_name(),
            self.model.get_attendance(),
            self.model.get_marks()
        )


# Main Program
student = StudentModel("Siva", "85%", 90)
view = StudentView()
controller = StudentController(student, view)

# Display initial data
controller.update_view()

print("\nAfter Updating Data\n")

# Update attendance and marks
controller.set_attendance("92%")
controller.set_marks(95)

# Display updated data
controller.update_view()