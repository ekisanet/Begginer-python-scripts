
import math
from math import pi
radius=float(input('Enter the radius of the circle: '))
area=pi*2*radius**2
print(f"Area Value:{area}")


class Cube3:
   def Open_door(self):
         print("Opened the door")
   def  __init__(self,color,material,windows):
     self.color=color
     self.material=material
     self.windows=windows
     
   def display_info(self):
       print(f"Color:{self.color} Material: {self.material} Windows:{self.windows}")
Annex=Cube3("blue","grill",4)

Annex.display_info()  
Annex.Open_door() 

 