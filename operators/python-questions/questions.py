# conditionals 

# a = int(input("Enter any number:"))
# if(a > 0):
#     print("Positive")
# else:
#     print("Negative")


# x = int(input("Enter your age:"))
# if(x < 18):
#     print("Minor")
# else:
#     print("Adult")

# pyt = input("Enter any string:")
# if(pyt == "python"):
#     print("It is equal")
# else:
#     print("It is not equal")


# num1 = int(input("Enter any number:"))
# num2 = int(input("Enter any number:"))
# if(num1 > num2):
#     print(num1)
# else:
#     print(num2)


# num = int(input("Enter any number:"))
# if(num % 2 == 0 ):
#     print("Number is even")
# else:
#     print("Number is odd")


# x = input("Enter any letter:")
# list = ["a","e","i","o","u","A","E","I","O","U"]
# if(x in list):
#     print("Vowel")
# else:
#     print("Consonant")



password =input("Enter a password:")
if(len(password) < 8):
    print("less then 8")
elif(len(password) == 8):
    print("equals to 8")
else:
    print("greater then 8")
