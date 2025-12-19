def hello():
    print("Hello world")

def calculate(x,y):
    print("sum of x and y ",x + y )

def getPassword():
    return 're354$3423'

func = {
    "email" : "h@gmail.com",
    "hello": hello,
    "sum" : calculate,
    "know-password" : getPassword
}

print(func["email"])
func["hello"]()
func["sum"](5,10)
password= func["know-password"]()
print(password)

