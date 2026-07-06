from models.student import Student
student = Student(
    1,
    "Wisdom",
    21,
    "Software Development"
)
print(student.to_dict())