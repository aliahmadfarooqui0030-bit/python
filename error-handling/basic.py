

loading = True

try:
    if(loading):
        print("Loading....")
    num = float(input("Enter a number : "))

    loading = False

    if(loading == False):
        print(num)
except Exception as message:
    print("Error occured ",message)

    try:
       a = 3/0
    except Exception as message:
       print("Message error : ",message)
finally:
    loading = False
    print("This task ended")
