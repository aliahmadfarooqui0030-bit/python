

try:
    num1 = int(input("Enter no 1 : "))
    num2 = int(input("Enter no 2 : "))
    result = num1 / num2
    print(result)
except Exception as Message:
    # print("You cannot divide by 0")
    print("Error ",Message)


print("Thanks you")

