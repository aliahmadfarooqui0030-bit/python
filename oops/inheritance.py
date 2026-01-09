class Car:
    brand = ""
    model = ""
    price = None
    fuel_type = ""

    def __init__(self,brand,model,price,fuel_type):
        self.brand = brand
        self.model = model 
        self.price = price
        self.fuel_type = fuel_type

    def show_details(self):
        return f"""
        brand = {self.brand} ,
        model = {self.model} , 
        price = {self.price} ,
        
"""
    

maruti400 = Car(brand="Maruti", model="S400", price=9494949, fuel_type="Petrol")
maruti_details = maruti400.show_details()
print(maruti_details)


# class ElectricCar:
#     brand = ""
#     model = ""
#     price = None
#     fuel_type = "Electric"
#     battery_size = None

#     def __init__(self,brand,model,price,battery_size):
#         self.battery_size = battery_size
#         self.brand = brand
#         self.model = model 
#         self.price = price

#     def show_details(self):
#         return f"""
#         brand = {self.brand} , 
#         model = {self.model} , 
#         price = {self.price} ,
#         battery_size = {self.battery_size}
# """

# tesla = ElectricCar(brand= "Tesla" , battery_size= "100kw" , model="94DU" , price= 50_00000)
# tesla_details = tesla.show_details()
# print(tesla_details)

class ElectricCar(Car):
    battery_size = ""

    def __init__(self,battery_size,brand,model,price):
        self.battery_size = battery_size
        super().__init__(brand,model=model,price=price,fuel_type="Electric")
    
    def show_details(self):
        return f"""
         brand = {self.brand} , 
         model = {self.model} , 
         price = {self.price} ,
         battery_size = {self.battery_size}
         fuel_type = {self.fuel_type}
"""


    
byd = ElectricCar(battery_size="400kw",brand="BYD",model="K40",price = 10000000)

byd_details = byd.show_details()
print(byd_details)
# print(f"""
# brand = {byd.brand}
# battery size = {byd.battery_size}
# model = {byd.model}
# price = {byd.price}
# fuel type = {byd.fuel_type}
# """)

