from operator import le
import random

print('''

████   ███   ████  ████ █   █  ███  ████  ████      ███  █████ █   █ █████ ████   ███  █████  ███  ████     
█   █ █   █ █     █     █   █ █   █ █   █ █   █    █     █     ██  █ █     █   █ █   █   █   █   █ █   █    
████  █████  ███   ███  █ █ █ █   █ ████  █   █    █  ██ ████  █ █ █ ████  ████  █████   █   █   █ ████     
█     █   █     █     █ ██ ██ █   █ █  █  █   █    █   █ █     █  ██ █     █  █  █   █   █   █   █ █  █     
█     █   █ ████  ████  █   █  ███  █   █ ████      ███  █████ █   █ █████ █   █ █   █   █    ███  █   █    ''')


alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['~','!','@','#','$','%','^','&','*','(',')','_','+','>','<']


print("Welcome to the PyPassword Generator!")
total_alphabets = int(input("How many alphabets would you like in your password?\n"))
total_symbols = int(input("How many symbols would you like?\n"))
total_numbers = int(input("How many numbers would you like?\n"))

# i=0
# password_list = []
# for letter in alphabets:
#     if total_alphabets > i :
#         i = i + 1 
#         rand_letters = alphabets[random.randint(0,25)]
#         password_list.append(rand_letters)
# print(f"Your Password is: {password_list}")

# j=0
# for symb in symbols:
#     if total_symbols > j :
#         j = j + 1  
#         rand_symbols = symbols[random.randint(0,14)]
#         password_list.append(rand_symbols)
# print(f"Your Password is: {password_list}")

# k=0
# for numb in numbers:
#     if total_numbers > k :
#         k = k + 1 
#         rand_numbers = numbers[random.randint(0,9)]
#         password_list.append(rand_numbers)
# print(f"Your Password is: {password_list}")

# password = ""
# random.shuffle(password_list)
# for passs in password_list:
#     # rand_password = password_list[random.randint(0, len(password_list))]
#     # password += rand_password
#     password += passs

# print(password)


####**************************************************************

password_list = []

for char in range (0, total_alphabets):
    password_list += random.choice(alphabets)

for char in range (0, total_symbols):
    password_list += random.choice(symbols)

for char in range (0, total_numbers):
    password_list += random.choice(numbers)

random.shuffle(password_list)

password = ""
for char in password_list:
    password += char

print(f"Your Password is: {password}")

