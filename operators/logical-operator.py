a = 4 > 5 
b = 10 > 9
print(a)
print(b)

age = 19
special_permit = False
driving_license = True

is_driving = (age >= 18) or special_permit or driving_license
print('driving eligible = ',is_driving)

is_driving = (age>= 18) and driving_license
print('driving eligible = ',is_driving)


is_admin = True 
reverse = not is_admin
print(reverse)

x = 5 
x += 5  # x = x + 1
print(x)


fruits = ["apple", "banana", "cherry"] 

a = "mango" in fruits
print(a)

print("-----------------------------------")

# or 

result1 = True or False 
result2 = "Ad" or "B"
print(result2)

result3 = "" or 4
print(result3)

result4 = "" or {} or []
print(result4)

# and 

result1 = "" and 33
print(result1)
result2 = 5 and [443] and -1 and {4,54,23}
print(result2)

