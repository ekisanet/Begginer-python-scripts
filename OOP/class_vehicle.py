class OutofFuelError(Exception):
   pass
class Vehicle:
    def __init__(self,make,model,year,mileage,fuel_capacity):
       self.make=make 
       self.model=model
       self.year=year
       self.mileage=mileage    
       self.fuel_capacity=fuel_capacity

    def drive(self,distance):
       distance+=1
    def refuel(self,fuel_amount):
       self.fuel_capacity>fuel_amount  
class Car(Vehicle):
    def  __init__(self,make,model,year,mileage,fuel_capacity,number_of_doors):
        super().__init__(make,model,year,mileage,fuel_capacity)
        self.number_of_doors=number_of_doors

    def drive(self):
        super().drive()
        self.fuel_amount=0.05*self.distance
        if self.fuel_amount<self.capacity:
            raise OutofFuelError("Car out of fuel")
        
class Truck(Vehicle):
    def  __init__(self,make,model,year,mileage,fuel_capacity,cargo_capacity,__current_load):
        super().__init__(make,model,year,mileage,fuel_capacity)
        self.cargo_capacity=cargo_capacity
        self.____current_load=__current_load

    def load_cargo(self,weight):
        self.weight-=1
        return self.weight

    def get_current_load(self,__current_load):
        return self.__current_load
    def uload_cargo(self,weight):
        self.weight.get()
        
    

        
        

        

   
       
