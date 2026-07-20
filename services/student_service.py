import json
from models.student import Student

class StudentService:
    def __init__(self):
        self.students = []
        self.file_path ="data/students.json"
        self.load_students()


    def add_student(self, student):
        self.students.append(student)
        self.save_students()

    def get_all_students(self):
        return self.students
    def find_student_by_id(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None
    def find_student_by_name(self, name):
        for student in self.students:
            if name.lower() in student.name.lower():
                return student
        return None
    def search_students(self,name):
        matches = []
        for student in self.students:
            if name.lower() in student.name.lower():
                matches.append(student)
        return matches if matches else None
    def update_student(self, student_id, name=None, age=None, course=None):
        for student in self.students:
            if student.student_id == student_id:
                if name:
                    student.name = name
                if age:
                    student.age = age
                if course:
                    student.course = course
                    
                return student
            self.save_students()
    def delete_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                self.save_students()
                return student
        return None
                
    def save_students(self):
        data = []  

        for student in self.students:
            data.append(student.to_dict())
        with open(self.file_path, "w") as file:
            json.dump(data, file, indent=4)
        print("Students saves successfully!")    

    def load_students(self):
        try:
            with open(self.file_path, "r") as file:
                data = json.load(file)
                self.students = [
                    Student.from_dict(student)
                    for student in data
                ]
                print("Students loaded successfully")
                return self.students
            
        except FileNotFoundError:
            print("No student file found, you may start with an empty file.")
            return []             
            
            
    



        