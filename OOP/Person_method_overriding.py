class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def greet(self):
        print(f'Hello, my  name is  {self.name}  and I am {self.age} years old.')
class Teacher(Person):
    def __init__(self, name, age,subject):
        super().__init__(name, age)
        self.subject=subject
    def greet(self):
        print(f'Hello, I am {self.name}, I teach {self.subject}, and I am {self.age} years old.')

person1=Person("Omar", 45)
teacher1=Teacher('Kubasi',34,'Computer Studies')

teacher1.greet()
person1.greet()
