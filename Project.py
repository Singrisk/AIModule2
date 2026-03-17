#                  Student Management System
# Build OOP-based system with add, delete, update, search functions
import csv
import os
from datetime import date # For calculationg date of birth
from typing import Iterator # To help with type hinting of file handling csv reader function.
from typing import Any # To help with type hinting of file handling csv writer function.

class Student:
    """
    Class Student is a user-defined class representing a student.
    It stores Roll Number, Name, Age, and Course.

    - to_detail(): returns (Roll_no, Name, Age)
    - to_course(): returns (Roll_no, Name, Course)
    - dob(): returns year of birth
    - __str__(): returns formatted student details
    """

    def __init__(self, Roll_no: int, Name: str, Age: int, Course: str) -> None:
        self.Roll_no: int = Roll_no
        self.Name: str = Name
        self.Age: int = Age
        self.Course: str = Course
    
    def to_detail(self) -> tuple[int, str, int]:
        return (self.Roll_no, self.Name, self.Age)
    
    def to_course(self) -> tuple[int, str, str]:
        return (self.Roll_no, self.Name, self.Course)
    
    def dob(self) -> int:
        return date.today().year - self.Age
    
    def __str__(self) -> str:
        return f"The Name of Student is {self.Name}. \nHe is born in {self.dob()}. \nHis Roll No. in the University is {self.Roll_no}. \nThe Applied course is {self.Course}. \n"
    

class StudentManagementSystem:
    """
    StudentManagementSystem manages student personal and academic records.

    Features:
    - add(): register a new student
    - delete(): remove an existing student
    - update(): modify student details
    - search(): retrieve student personal details
    - search_academics(): retrieve student academic details
    - display_students(): show all registered students
    - display_courses(): show all active courses
    """

    SCHOOL: str = "D.A.V. Public School"
    ADDRESS: str = "B.R.S. Nagar, Ludhiana"
    FILE1: str = "StudentRecords.csv"
    FILE2: str = "StudentAcademics.csv"
    VALID_COURSES: tuple[str, str, str, str] = ('MEDICAL', 'NONMEDICAL', 'GENERAL', 'GENERALWITHCS')

    def __init__(self) -> None:
        print(f"-----------------------------------------------------------------------------------\nWelcome to {self.SCHOOL} Management System. \nIt is situated at {self.ADDRESS}. ")
        self.StudentTable: dict[int, Student] = {}
        self.Courses: set[str] = set()
        self.load()

    def load(self) -> None:
        if not os.path.exists(self.FILE1):
            return

        with open(self.FILE1, "r", newline="") as file1, open(self.FILE2, "r", newline="") as file2:
            reader1: Iterator[list[str]] = csv.reader(file1)
            reader2: Iterator[list[str]] = csv.reader(file2)

            for row1, row2 in zip(reader1, reader2):
                Roll_no, Name, Age = row1
                Roll_no, Name, Course = row2

                student: Student = Student(int(Roll_no), Name, int(Age), Course)
                self.StudentTable[int(Roll_no)] = student
                self.Courses.add(Course)

    def save_to_file(self) -> None:
        with open(self.FILE1, "w", newline="") as file1, open(self.FILE2, "w", newline="") as file2:
            writer1: Any = csv.writer(file1)
            writer2: csv._writer = csv.writer(file2)

            for student in self.StudentTable.values():
                writer1.writerow(student.to_detail())
                writer2.writerow(student.to_course())

    def add(self, student_id: int, Name: str, Age: int, Course: str) -> None:
        try:
            if student_id in self.StudentTable:
                raise ValueError("Student ID already exists. ")

            elif student_id < 0 or student_id>=1500:
                raise ValueError("Invalid Roll Number!\n         Try Again")
            
            elif not Name.replace(" ", "").isalpha():
                raise ValueError("Give a Valid Name!\n          Try Again")
            
            elif Age < 0 or Age>=18:
                raise ValueError("Given Age is either not possible or not possible in case of student!!\n                   Try Again")
            
            elif Course not in self.VALID_COURSES:
                raise ValueError("Give Valid Course Name!!\n         Try Again")
            
            student: Student = Student(student_id, Name, Age, Course)
            self.StudentTable[student_id] = student
            self.Courses.add(Course)
            self.save_to_file()

            print("Good Work! Student added successfully!!")

        except ValueError as ve:
            print("Error:", ve)

    def delete(self, student_id: int) -> None:
        try:
            if student_id not in self.StudentTable:
                raise KeyError("You have given a roll number, which is not registered with us. ")

            Course: str = self.StudentTable[student_id].Course
            del self.StudentTable[student_id]

            # update set safely
            if Course not in [s.Course for s in self.StudentTable.values()]:
                self.Courses.discard(Course)

            self.save_to_file()
            print("Good Work! Student deleted successfully!!")

        except KeyError as ke:
            print("Error:", ke)

    def update(self, student_id: int, Name: str, Age: int, Course: str) -> None:
        try:
            if student_id not in self.StudentTable:
                raise KeyError("You have given a roll number, which is not registered with us. ")

            student: Student = self.StudentTable[student_id]

            if Name:
                student.Name = Name
            if Age:
                student.Age = Age
            if Course:
                self.Courses.discard(student.Course)
                student.Course = Course
                self.Courses.add(Course)

            self.save_to_file()
            print("Good Work! Student updated successfully!!")

        except KeyError as ke:
            print("Error:", ke)

    def search(self, student_id: int) -> None:
        try:
            if student_id not in self.StudentTable:
                raise KeyError("You have given a roll number, which is not registered with us. ")

            print("Student Found:", self.StudentTable[student_id].to_detail())

        except KeyError as ke:
            print("Error:", ke)
    
    def searchAcademics(self, student_id: int) -> None:
        try:
            if student_id not in self.StudentTable:
                raise KeyError("You have given a roll number, which is not registered with us. ")

            print("Student academics detail:", self.StudentTable[student_id].to_course())

        except KeyError as ke:
            print("Error:", ke)

    def display_students(self) -> None:
        if not self.StudentTable:
            print("No students have yet registered with us.")
            return

        for student in self.StudentTable.values():
            print(student)
    
    def display_courses(self) -> None:
        print("Available Courses:", self.Courses)
    
sms: StudentManagementSystem = StudentManagementSystem()

'''
This menu-driven loop allows the user to interact with the
StudentManagementSystem by choosing operations such as:

1. Add a student
2. Delete a student
3. Update student details
4. Search for a student
5. Display all students
6. Display available courses
7. Exit the application
'''

while True:
    print("\n=========================== Student Management System ===========================")
    print("1 Add Student")
    print("2 Delete Student")
    print("3 Update Student")
    print("4 Search Student")
    print("5 Display All Students")
    print("6 Display Courses")
    print("7 Exit")

    try:
        choice: int = int(input("Enter the Index number of function, you want to perform: "))

        if choice == 1:
            Roll_no: int = int(input("Roll Number: "))
            Name: str = input("Name: ")
            Age: int = int(input("Age: "))
            Course: str = input("Course(in Capital Letters): ")
            sms.add(Roll_no, Name, Age, Course)

        elif choice == 2:
            delete_Rollno: int = int(input("Roll Number: "))
            sms.delete(delete_Rollno)

        elif choice == 3:
            Roll_no: int = int(input("Roll Number: "))
            Name: str = input("New Name (blank to skip): ")
            Age: int = input("New Age (blank to skip): ")
            Course: str = input("New Course (blank to skip): ")

            sms.update(
                Roll_no,
                Name if Name else None,
                int(Age) if Age else None,
                Course if Course else None
            )

        elif choice == 4:
            search_Rollno: int = int(input("Roll Number: ")) # Good Example of function chaining.
            sms.search(search_Rollno)

        elif choice == 5:
            sms.display_students()

        elif choice == 6:
            sms.display_courses()

        elif choice == 7:
            print("All documents are saved in their respective files. \nAs per your choice, you are exited!!! ")
            break

        else:
            print("No functionality for this choice. Please, don't take any number. ")

    except ValueError:
        print("You entered a value that is not a whole number, which is why this error occurred.")
