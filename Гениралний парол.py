import random

chars = "abcderf4945lkdfjo;we;jifjsdlkjfvs"
password = ""

for i in range(8):
    password += random.choice(chars)
    
print(password)


# dz

import random

all = "lakdfjopawfiejkdf0esjkfo-we9pguoj;lvs65478+\-8w7efj9w8yoeyfiujs4748-+-874"
password = ""

for i in range(10):
    password += random.choice(all)

print(password)

import random
import string

length = int(input("Введите длину пароля: "))

chars = string.ascii_letters + string.digits

password = ""

for i in range(length):
    password += random.choice(chars)

print("Ваш пароль:", password)


import random

chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

length = int(input("Введите длину пароля: "))

password = ""

for i in range(length):
    password += random.choice(chars)

print("Ваш пароль:", password)