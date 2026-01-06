class BankAccount:
    name = "" # attributes
    dob = ''
    _mobile_no = None # warning : do not change mobile_no direclty
    adhaar_no = None
    __pancard_no = ""

    def __init__(self,name,dob,mobile_no,adhaar_no,pancard_no):
        self.name = name 
        self.adhaar_no = adhaar_no
        self.dob = dob
        self.__pancard_no = pancard_no
        self._mobile_no = mobile_no

    def getPancard(self): # getter 
        return self.__pancard_no
    
    def getDob(self): # getter
        return self.dob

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
    dob= "3/3/25",
    adhaar_no = 35934534943
)   

# print(person1.mobile_no)
print(person1._mobile_no)
person1._mobile_no = 93030330033 # mistake 
print(person1._mobile_no)
print("pancard no : ",person1.getPancard())

person1.__pancard_no = "KDDKF445"
print(person1.__pancard_no)

print("pancard no : ",person1.getPancard())



print(person1.getDob(),person1.dob)
person1.dob = "12/12/2026"
print(person1.getDob(),person1.dob)