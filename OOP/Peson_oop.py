class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class Student(Person):
    def __init__(self,name,age,student_id):
        super().__init__(name,age)
        
        self.student_id=student_id
    def  display(self):
        print(f'Student name: {self.name}')
        print(f'Student age: {self.age}')
        print(f'Student ID: {self.student_id}')

student1=Student("WENDY",23,1089)
student1.display()