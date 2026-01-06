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

    def changeMobileNo(self,mobile_no): # setter
        mobile_no = str(mobile_no)
        if len(mobile_no) < 10 or len(mobile_no) > 10:
            return False
        self.mobile_no = int(mobile_no)
        return self.mobile_no


 


person1  = BankAccount(
    name="Mohd Hamza",
    pancard_no="52ffsdf32",
    mobile_no=94239423900,
    dob= "3/3/39",
    adhaar_no = 35934534943
)

print(person1.mobile_no)    

result = person1.changeMobileNo(90404000009)

if(not result):
    print("Fail to change number")
else:
    print(person1.mobile_no)


# print(person1.mobile_no)
# person1.mobile_no = 93030330033
# print(person1.mobile_no)