
class Student:
   school_name="ABC High School"
def __init__(self,name,adm_no):
    self.name=name
    self.adm_n0=adm_no

def display_info(self):
   
   print(f"Student name:{self.name}" )
   print(f"Student adm:{self.adm}")
   print(f"School Name:{Student.school_name}")

def check_pass(self,mark):
   if mark>=50:
      print(f{self.name} has passed)
   else:
      print(f"{self.name} has Failed")   

student1=Student("Alice",101)
student2=Student("Bob",102)

student1.display_info()
student2.display_info()

student1.check_pass(75)
student1.check_pass(40)