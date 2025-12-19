a = 5

def xyz():
    global username
    username = "zod"
    print("xyz:",a,username)

xyz()
print(username)