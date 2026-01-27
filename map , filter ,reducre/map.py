# map , filter , reduce 

a = [1,2,3,4,5]

def make_square(e):
    # print(e)
    if e <= 3:
        return e
    else : 
        return e ** 2       # 1,4,9,16,25

result = map(make_square,a)
print(list(result))

