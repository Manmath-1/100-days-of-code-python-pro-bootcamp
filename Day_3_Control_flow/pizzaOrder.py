print("Welcome to Python Pizza Deliveries")
size = input("What size pizzas do you want? S, M or L: ").upper().strip()
pepperoni = input("Do you want pepporoni on your pizza? Y or N: ").upper().strip()
extraCheese = input("Do you want extra Cheese? Y or N: ").upper().strip()
bill =0

###Checking Size
if size == "S":
    bill += 15

elif size == "M":
    bill += 20

elif size == "L":
    bill += 25
    
else :
    print("You have typed the wrong inputs. ")

###Checking Pepperoni
if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3

###Checking ExtraCheese
if extraCheese == "Y":
    bill += 1

print(f"Your final bill is ${bill}.")
