# number = int(input("Type a number: "))
# if number % 2 == 0:
#     print(f"{number} is even")
# else:
#     print(f"{number} is odd")

#print(number % 2 ==0 )




print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0 

if height >=120 :
    print("You can ride the rollercoaster")
    age = int(input("what is your age? "))
    if age <=12:
        print("Child ticket are $5.")
        bill += 5
    elif age <=18:
        print("Youth ticket are $7.")
        bill += 7
    elif 45 <= age <=55:
        print("Everything is going to be fine. Have a free ride on us!")
    else:
        print("Adult ticket are $12")
        bill +=12

    wantsPhoto = input("Do you want to have a photo take? Type y for Yes and n for No.\n").lower()
    
    if wantsPhoto == "y" :
        bill += 3
    print(f"Your ticket price is ${bill}")
   
else:
    print("Sorry you have to grow taller before you can ride")
