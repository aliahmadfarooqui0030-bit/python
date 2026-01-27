import math


class Circle:
    def area(self,radius):
        return math.pi * (radius ** 2)

class Square:
    def area(self,side):
        return side * side 
    

c1 = Circle()
area_of_c1 = c1.area(4)
print(area_of_c1)

s1 = Square()

area_of_s1 = s1.area(5)
print(area_of_s1)