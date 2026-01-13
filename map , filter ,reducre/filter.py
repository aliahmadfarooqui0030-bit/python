a = [1, 0,2,3,4,-5, -4 ]

def filter_negative(e):
    if e >= 0:
        return e

result = filter(filter_negative,a)
print(list(result))

