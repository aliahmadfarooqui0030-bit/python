class bankAccount:
    name = ""
    dob = ''
    mobile_no = None
    aadhaar_no = None
    pancard_no = ""

    def __init__(self,name,mobile_no,aadhaar_no,pancard_no,dob):
        print("constructor called when object is created")
        # print(name)
        self.name = name
        self.aadhaar_no = 5464565556
        self.pancard_no = 67567557667
        self.dob = "12/12/12"



person1 = bankAccount(
    name = "Mohd",
    mobile_no = '5476547757',
    aadhaar_no = "3763894734",
    pancard_no = "56874658564",
    dob = "2/3/2025"

)
print(person1.name)
print(person1.aadhaar_no)

person2 = bankAccount(
    name = "Ali",
    mobile_no = 9879484584,
    dob = "12/12/12",
    aadhaar_no = 5757857878,
    pancard_no = 78678677798,

)
print(person2.name)
print(person2.dob)