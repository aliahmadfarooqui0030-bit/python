
# for i in range(10):

#     if i == 5:
#         break
#     print(i)

# for i in range(10):
#     if(i % 2 == 0):
#         pass
#     print(i)


# sentence = input("Enter a string : ")
# vowels = "aeiouAEIOU"

# for char in sentence:
#     if (char in vowels or char == " "):
#         continue
#     else:
#         print(f"{char}")

# no_of_vowels = 0
# for char in sentence:
#     if(char in vowels):
#         no_of_vowels = no_of_vowels + 1

# print(no_of_vowels)


# for num in range(1,51):
#     if(num % 2 == 0):
#         print(f"{num} = even")
#     else:
#         print(f"{num} = odd")


# for num in range(1,101):
#     if(num % 23 == 0):
#         break
#     print(num)



# number = int(input("Enter a num : "))

# is_prime = True

# for num in range(2,number):
#     if(number % num == 0):
#         is_prime = False
#         break

# print(is_prime)


st = input("enter a string : ")
# GHBN , <----
reverse_st = st[::-1]
print(reverse_st)
if(st == reverse_st):
    print("Palidrone")
else:
    print("not palindrome")
