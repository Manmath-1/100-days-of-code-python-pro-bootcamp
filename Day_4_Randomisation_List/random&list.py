import my_module
# print(my_module.my_favourite_number)

import random

# random_number_0_to_1 = random.random() * 100
# print(f"{random_number_0_to_1:.1f}")
# print(format(random_number_0_to_1, ".1f"))
# print(round(random_number_0_to_1, 1))
###*******These are the different ways to round a number to 1 decimal place*******###


# random_integer = random.randint(0,1)
# if random_integer == 0:
#     print("Heads")
# else:
#     print("Tails") 


# list1 = [1,"Hello","whatsUp",4,5, 1]
# print(list1) 

# set1 = {"Hello",2,"Hello"}  #Unique Values 
# print(set1)                 #'set' object is not subscriptable means set1[2] will not work

# tuple1 = (1,2,"Hello",1)
# print(tuple1)


# friends = ["Alice","Bob","Charlie","David","Emanuel"]

# # random_integer = random.randint(0,4)
# # whoPaysBill = friends[random_integer]
# # print(whoPaysBill)

# print(random.choice(friends))





fruits = ["Strawberries", "Nectarines", "Apples", "Grapes", "Peaches", "Cherries", "Pear"]
vegetables = ["Spinach", "Kale", "Tomatoes", "Celery", "Potatoes"]
dirty_dozen = [fruits, vegetables]
print(dirty_dozen)

answer = [[f.upper()]for f in fruits]
print(answer)
