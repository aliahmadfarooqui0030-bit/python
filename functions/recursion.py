def xyz(num):
    print(num)
    num = num - 1
    if(num == 0):
        return
    xyz(num)

# xyz(5)

import math 

a = math.factorial(5) # 5 * 4 * 3 * 2 * 1 = 120
# print(a)

x = 5
result = 1
for num in range(1,x + 1):
    result = result * num  # result = 24 , num = 5

# print(result)


def fact(num):             # 5 * 4 * 3 * 2 *  1 * None
    # print(num)
    if(num <= 0):
        return 1
    return num * fact(num - 1)  # f1 = 5  f2 = 4  f3  f4 ....... 
                # 5 4 3 2 1 

y = fact(num = 5)   # 5 * 4 * 3 * 2 * 1 
print(y)