person = {"name": "Amit", "age": 19}
print(person["name"])

book = {"title": "Python", "price": 350}
book["price"]=400
print(book)


mobile = {"brand": "Samsung"}
mobile["model"]="m21"
print(mobile)


city = {"name": "Mumbai", "state": "Maharashtra"}
city.pop("state")
print(city)


animal = {"type": "Dog", "legs": 4}
del animal["legs"]
print(animal)


laptop = {"brand": "HP", "ram": "8GB"}
a = laptop.get("ram")
print(a)


food = {"item": "Pizza", "price": 250}
a = food.keys()
print(a)


