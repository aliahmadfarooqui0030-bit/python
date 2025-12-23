class BankAccount:
    name = "mohd hamza"
    dob = '3/02/23'
    mobile_no = 94553452323
    adhaar_no = 4534_5445_5434
    pancard_no = "F342H42343"

# form ---> bank account
# class ---> object / instance

person1 = BankAccount() # creating object by using BankAccount class
print("person1 : ",person1)
person2 = BankAccount() 
print("person2 : ",person2)


class Animal:
    sound = "meow meow"
    color = "black"

animal1 = Animal()
print("animal1 : ",animal1)