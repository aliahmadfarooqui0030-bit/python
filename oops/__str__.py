class BankAccount:
    name = "mohd hamza" # attributes
    dob = '3/02/23'
    mobile_no = 94553452323
    adhaar_no = 4534_5445_5434
    pancard_no = "F342H42343"

    def __str__(self):
        return f"""
name = {self.name}
dob = {self.dob}
mobile_no = {self.mobile_no}
"""

person1 = BankAccount()
print(person1)
person1_name = person1.name 

# print("person1 name : ",person1_name)
# print("person1 dob : ",person1.dob)
# print("person1 pandcard",person1.pancard_no)

person2 = BankAccount()
print(person2)
