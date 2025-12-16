import math 

def calculateCircumference(radius = 5): # 5 is default value if no argument is passed
    print(radius)
    return round(2 * math.pi * radius,3)

circumference1 = calculateCircumference()
print(circumference1)
circumference2 = calculateCircumference(10)
print(circumference2)