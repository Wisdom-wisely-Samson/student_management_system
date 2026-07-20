from models.student import Student
from services.student_service import StudentService

service = StudentService()
def display_menu():
    print("\n" + "=" * 40)
    print("     STUDENT MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    print("=" * 45)
while True:
    display_menu()

    choice = input("Select an option")

    if choice == "1":
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        age = int(input("Enter Student Age: "))
        course = input("Enter the Course: ")

        student = Student(student_id, name, age, course)
        existing = service.find_student_by_id(student_id)
        if existing:
            print("Student ID already exist, try another ID")
        else:
            service.add_student(student)
            print(f"{student.name} has been added successfully!")
    elif choice == "2":
        students = service.get_all_students()

        if not students:
            print("No students found!")

        else:
            print("\n Student List")
            print("-" * 45)
            for student in students:

                data = student.to_dict()
                for key, value in data.items():
                    print(f"{key}: {value}")
                print("-" * 45)

    elif choice == "3":

        name = input("Enter Student's name you want to search: ")
        results = service.search_students(name)

        if results:
            for student in results:
               print(f"Found {student.name}!")
               for key, value in student.to_dict().items():
                   print(f"{key}: {value}")
        else:
            print("Student not found")
    
    elif choice == "4":

        student_id = int(input("Enter Student ID: "))
        name = input("Enter new name (or leave blank to persist the current): ")
        age_input = input("Enter new age (or leave blank to persist the current): ")
        course = input("Enter new age (or leave blank to persist the current): ")

        update_student = service.update_student(
            student_id, 
            name=name if name else None,
            age=int(age_input) if age_input else None,
            course=course if course else None
            )
        print(f"{update_student.name}'s information has been updated successfully!")
    
    elif choice == "5":
        student_id = int(input("Enter Student ID to delete: "))
        student = service.find_student_by_id(student_id)

        if student:
           confirm = input(f"Are you sure you want to delete {student.name} ? (y/n): ")
           if confirm.lower() == "y":
               deleted = service.delete_student(student_id)
               if deleted:
                print(f"Student with ID {student.student_id} has been deleted successfully!")
               else:
                   print("Delete Failed!")
           else:
               print("Delete councelled!")       
        else:
            print("Not found!")
    
    elif choice == "6":
        print("Thanks for managing your students!")
        break
    else:
        print("Invalid input, try again!")
    


        






