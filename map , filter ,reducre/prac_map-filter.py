# map

# a = [1,2,3,4,5,6,-7]

# def make_square(e):
#     if e < 0:
#         return e
#     else:
#         return e**2
# result = map(make_square,a)
# print(list(result))



# filter


# a = [1,2,3,-4,5,6,-7]

# def filter_negative(e):
#     if e >= 0:
#         return e
# result = filter(filter_negative,a)
# print(list(result))


#question



products = [ { "name" : "Apple", "price" : 100, "quantity" : 10 }, { "name" : "Samsung", "price" : 200, "quantity" : 5 }, { "name" : "Sony", "price" : 300, "quantity" : 3 }, { "name" : "LG", "price" : 400, "quantity" : 2 }, { "name" : "Huawei", "price" : 500, "quantity" : 1 }, { "name" : "Xiaomi", "price" : 600, "quantity" : 1 } ]

def filter_products(e):
    # print(e)
    if e["price"] < 400:
        return e
    
result = filter(filter_products,products)
print(list(result))

    