import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

user_input = int(input("Choose rock(0), paper(1),or scissor(2): "))

if user_input == 0:
    print (rock)
elif user_input == 1:
    print(paper)
elif user_input == 2:
    print(scissors)
else:
    print("Invalid input")
    exit()

computer_choice = random.randint(0,2)
print("Computer chose: ")

if computer_choice == 0:
    print(rock)
elif computer_choice == 1:
    print(paper)
elif computer_choice == 2:
    print(scissors)

if user_input == 1 and computer_choice == 0:
    print ("You win")
elif user_input == 1 and computer_choice == 2:
    print ("You lose")
elif user_input == 2 and computer_choice == 1:
    print ("You win")
elif user_input == 2 and computer_choice == 0:
    print ("You lose")
elif user_input == 0 and computer_choice == 2:
    print("You win")
elif user_input == 0 and computer_choice == 1:
    print("You lose")
else:
    print("Draw")
