class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

class Student(Person):
    def __init__(self, name, age, course):
        Person.__init__(self, name, age)
        self.course = course
    def display(self):
        Person.display(self)
        print(f"Course: {self.course}")

class Exam(Student):
    def __init__(self, name, age, course, marks):
        Student.__init__(self, name, age, course)
        self.marks = marks  
    def calculate_total(self):
        return sum(self.marks)
    def display(self):
        Student.display(self)
        print(f"Marks: {self.marks}")
        print(f"Total Marks: {self.calculate_total()}")

exam_student = Exam("Shreya", 18, "Physics", [70, 80, 90])
exam_student.display()
