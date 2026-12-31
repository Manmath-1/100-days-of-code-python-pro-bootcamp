import random
rock = ''' 
   ________
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''   
 __________
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = ''' 
   ________
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images =[rock, paper, scissors]

#User Choice
user_choice = int(input("what do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors."))

if user_choice == 0 or  user_choice == 1 or user_choice == 2 : # user_choice >=0 and user_choice<=2:
    # if user_choice == 0:
    #     print(rock)
    # elif user_choice == 1:
    #     print(paper)
    # else:
    #     print(scissors)

    print(game_images[user_choice])
    
    #Computer Choice
    print("Computer Chose: ")
    computer_choice = random.randint(0,2)
    # if computer_choice == 0:
    #     print(rock)
    # elif computer_choice == 1:
    #     print(paper)
    # else :
    #     print(scissors)

    print(game_images[computer_choice])

    # Rules of Rock Paper Scissors

    if user_choice == 0 and computer_choice == 0 or user_choice == 1 and computer_choice == 1 or user_choice == 2 and computer_choice == 2: # user_choice == Computer_choice 
        print("It's a Draw")
    elif user_choice == 0 and computer_choice == 2 or user_choice == 1 and computer_choice == 0 or user_choice == 2 and computer_choice == 1:
        print("You Won!😜")
    else:
        print("You Lose!🥲")
else:
    print("Invalid Input. GameOver!")