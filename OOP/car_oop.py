class Car:
    def __init__(self,brand,model,speed):
        self.brand=brand
        self.model=model
        self.speed=speed

    def accelerate(self):
        self.speed+=10

    def brake(self):
       self.speed-=5
    def display(self):
        print(f"Brand : {self.brand}")
        print(f"Model : {self.model}")
        print(f"Speed : {self.speed}")
        print(f"Acceleration : {self.accelerate()}")
        print(f"Brakes : {self.brake()}")
car1=Car('Hilux','Toyota',65)
car2=Car('Ford','Mustang',78)

car1.display()
car2.display()


        