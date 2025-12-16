a = "Hamza"
b = a.upper()

print(b)
print(a)

email = "HAMza@gMail.com"
correct_email = email.lower()

print(correct_email)

username = "                  Hamza            "
username = username.strip()
print(username)


sample =  "Hello-world-Hello"
sample = sample.replace("-"," ")
print(sample)


s = "+91 534534345"
is_correct_country = s.startswith("+91")
print(is_correct_country)

b = "sample.py"

is_python_file = b.endswith(".txt")
print(is_python_file)


email = "hamza@gmail.com"
is_email_lowercase = email.islower()
print("email = ",is_email_lowercase)

c = "HAMZA3"
b = c.isupper()
print(b)

g = "45345354"

is_digit = g.isdigit()
print("isDigit",is_digit)

name = "MohdHamza"
is_correct_name = name.isalpha()
print("is_correct_name = ",is_correct_name)


email = "hamza@@gmail.com"
count_a = email.count("gmail")
print(count_a)


a = "this is a boy"
a = a.title()
print(a)

b = "mohd hamza"
b = b.capitalize()
print(b)


first_name = "Mohd"
last_namme = "Hamza"
full_name = first_name + " " + last_namme
print(full_name)



# spilt() 

# file1  = "001-python-conditionals-question.py"
# file2 = "001-java-conditionals-question.java"

# tech1 = file1.split("-")
# tech2 = file2.split("-")

# print(tech1[1])
# print(tech2[-1])

file1 = "001-python-conditionals-question.py"
file2 = "001-java-conditionals-question.java"

tech1 = file1.split("-")
tech2 = file2.split("-")

print(tech1)
print(tech2[-1])


# join()

file_list = ['01', 'python', 'conditionals', 'question.py']
file_str = "---".join(file_list)
print(file_str)
















