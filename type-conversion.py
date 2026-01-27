
# _______ string to number ___________
a = "3"
b = 2
# print(type(b))
# result = pow(b,a)  # result_a = pow(a,3) # unsupported operand type(s)
result = pow(b,int(a))
print(result)

# print(result_a)

import math 

a = int(float(input("enter a number : ")))
print(f"type of {a} = ",type(a))

age = abs(a)
print(age)


# _______ number to string ___________

a = 45.545
print(type(a))
b = str(a)
c = b.replace("5","9")
print(c)
print(b,type(b))


# ____tuple_to_list_____

t = (1,2,3,4)
l = list(t)
print(l, type(l))

# __value to boolean___

a = ""
a_in_bool = bool(a)
print(a_in_bool)
