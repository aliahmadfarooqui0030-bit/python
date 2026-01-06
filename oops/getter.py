class BankAccount:
    name = "" # attributes
    dob = ''
    mobile_no = None
    adhaar_no = None
    pancard_no = ""



    def __init__(self,name,dob,mobile_no,adhaar_no,pancard_no):
        self.name = name 
        self.adhaar_no = adhaar_no
        self.dob = dob
        self.pancard_no = pancard_no
        self.mobile_no = mobile_no
    
    # def __str__(self):
    #     return "Str result"

    def getNameMobileNo(self):
        print(f"name = {self.name} ,mobile no =  {self.mobile_no}")
        return self.name , self.mobile_no  # getter 


person1  = BankAccount(
    name="Mohd Hamza",
    pancard_no="52ffsdf32",
    mobile_no=942394239,
    dob= "3/3/39",
    adhaar_no = 35934534943
)


# print(person1.mobile_no)
# print(person1.dob)
person1_name,person1_mobile_no  = person1.getNameMobileNo()
print(person1_name , person1_mobile_no)    


person2  = BankAccount(
    name="Sadiq",
    pancard_no="52ffsdf32",
    mobile_no=9555343543,
    dob= "3/3/39",
    adhaar_no = 35934534943
)

person2.getNameMobileNo()