
import math

def circle_area(radius):
    return math.pi * radius * radius

radius = float(input("Enter radius of the circle: "))
area = circle_area(radius)

print(f"Area of the circle = {area:.2f}")
