import math 

result1 = math.factorial(5)
print(result1)

num = int(input("enter no : "))

result = 1

for i in range(1,num+ 1):
    result = result * i # 1 , 2 , 6 , 24, 120

print(result)