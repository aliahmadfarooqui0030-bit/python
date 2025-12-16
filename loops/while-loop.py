counter = 0

while counter <= 10:
    print("counter value " , counter)
    counter = counter + 1

while True:
    value = input("Enter something : ")
    if value == "exit":
        break


l = [77,99,88,55,99]
i = 0

while i < len(l):  # i < 5
    print(l[i]) 
    i = i + 1