class Student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    

    def display(self):
         print(f' Name :{self.name}')
         print(f' Age :{self.age}')
         print(f' Marks :{self.marks}')
         print(f' Average :{self.average():.2f}')
         print()
    def average(self):
        return sum(self.marks)/len(self.marks)


student1=Student('Abel',23,[76,58,65])
student2=Student('Boby',56,[90,67,32])


student1.display()
student2.display()
