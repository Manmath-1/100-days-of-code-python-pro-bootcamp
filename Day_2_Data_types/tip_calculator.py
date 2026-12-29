# # Subscripting
# print("Hello"[0:-2])

# #string
# print("123"+"345")

# #Integer = Whole number
# print(123+345)

# # Large Integer
# print(123_345_456)

# #Float= Floating Point Number
# print(3.14159)

# # Boolean
# print(True and False)

# print(type("string"))
# print(type(123))
# print(type(123.345))
# print(type(True))

# print(int("123")+int("456"), "Done")

# print("Number of letters in your name:",len(input("Enter your name:")))

#  BODMAS L--> R 

# import random

# bmi = random.randint(50, 90)/random.uniform(1.2,1.8) ** 2
# print(round(bmi, 2 ))

print("Welcome to the tip calculator!")
total_bill=float(input("what was the total bill? $"))
tip= int(input("what percentage tip would you like to give? 10, 12, or 15? "))
people=int(input("How many people to split the bill?"))
contribution = total_bill + (total_bill * tip / 100) /people
print(f"Each person should pay: ${contribution:.2f}")

# The .2f rounds the number to 2 decimal places and adds a $ sign in front of it.