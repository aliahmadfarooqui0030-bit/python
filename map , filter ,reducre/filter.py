a = [1, 0,2,3,4,-5, -4 ]

def filter_negative(e):
    if e >= 0:
        return e   # 1 , 0 , 2 , 4 , 

result = filter(filter_negative,a)

x = set(result)
print(x)
y = tuple(x)
print(y)