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

