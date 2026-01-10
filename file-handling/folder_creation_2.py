import os 

print("--->",os.getcwd())

# try:
#   os.mkdir('./tuple')
# except Exception as message:
#   print(message)

folder_name = input("Enter folder name : ")

if os.path.exists(folder_name):
    print("folder already exists")
else:
    os.mkdir(folder_name)