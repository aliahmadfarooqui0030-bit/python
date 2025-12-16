import math 




length = 10
width = 5

area = length*width
print("area =",area)

distance = 240
time = 4

speed = distance/time
print("speed=",speed)

temperature = 30
fahrenheit = (temperature*9/5)+32

print("fahrenheit =",fahrenheit)



stu1 = 6
stu2 = 5.4
stu3 = 7

average_height = (stu1+stu2+stu3)/3
print("average height = ",average_height)
a=round(average_height,2)
print(a)

num = 500
a = math.sqrt(num)
print("sqrt of ",num ,"is =",a)


base = 3
power = 10
result = base**power
print("the result of ",base , "to the power ", power, "=",result)

# the result of 4 to the power 8 = 65536

from decimal import Decimal

a = Decimal("0.2") + Decimal("0.2") + Decimal("0.2") - Decimal("0.6")
print(a)