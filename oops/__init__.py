class BankAccount:
    name = "" # attributes
    dob = ''
    mobile_no = None
    adhaar_no = None
    pancard_no = ""

    def __init__(self,name,adhaar_no,mobile_no,pancard_no,dob):
        print("constructor called when object is created")
        self.mobile_no  = mobile_no
        self.adhaar_no = adhaar_no
        self.pancard_no = pancard_no
        self.name = name 
        self.dob = dob

        



person1 = BankAccount(
    name= "fdgdf",
    pancard_no="3423983293",
    mobile_no= 94234393,
    dob="32/24/3243",
    adhaar_no= "98438249323"
    )

print(person1.name)

