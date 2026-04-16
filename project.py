import random

import string

# print(string.ascii_letters)
# print(string.digits)
# print(string.punctuation)


pass_len = int(input("Enter the length of the password: "))
char_values = string.ascii_letters + string.digits + string.punctuation


#Using For Loop:

# password = ""
# for i in range(pass_len):
#     password += random.choice(char_values)

# print("Your Generated Password:", password)



#Using List Comprehension

res = [random.choice(char_values) for i in range(pass_len)]

password = "".join(res)

print("Your Generated Password:", password)

