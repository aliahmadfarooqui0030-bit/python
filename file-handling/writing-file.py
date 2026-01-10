name = input("Enter file name : ")
w = open(name,"w")
w.write("")


for i in range(1,21):
    f = open(f"./python-{i}.py","w")
    f.write(f"print('Hello World {i}')")