class Student:
    def __init__(self, name, roll):  # constructor
        self.name = name
        self.roll = roll
        self.course = []

    def enroll(self, course):  # method
        self.course.append(course)

    def info(self):
        return f"{self.roll}: {self.name} --> {self.course}"


s1 = Student("Ayesha", 101)
# OBJECT 1

s2 = Student("Hamza", 102)
# OBJECT 2

s1.enroll("Python")
s1.enroll("FastAPI")

print(s1.info())
print(s2.info())