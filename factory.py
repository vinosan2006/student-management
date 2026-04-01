# Product Classes
class Student:
    def get_role(self):
        pass


class Admin(Student):
    def get_role(self):
        return "Admin: Manage students, attendance, and marks"


class Teacher(Student):
    def get_role(self):
        return "Teacher: Record attendance and marks"


class StudentUser(Student):
    def get_role(self):
        return "Student: View attendance and marks"


# Factory Class
class UserFactory:
    def create_user(self, user_type):
        if user_type == "admin":
            return Admin()
        elif user_type == "teacher":
            return Teacher()
        elif user_type == "student":
            return StudentUser()
        else:
            return None


# Main Program
factory = UserFactory()

user1 = factory.create_user("admin")
user2 = factory.create_user("teacher")
user3 = factory.create_user("student")

print(user1.get_role())
print(user2.get_role())
print(user3.get_role())