# a = 5 

def xyz():
    username = "zod"  # local variable 
    print("xyz : ",a,username)

a = 5
# xyz()
# a = 6 # error 
# print(username)


# ___________________________________________________________

email = "h@gmail.com" # global variable

def showDetails():
    # print(email)
    global email
    email = "h@yahoo.com" # local
    print(email)

showDetails()
print(email)





# for i in range(1,6):
#     hhh = i - 3
#     pass 

# print(hhh)
# print(i)