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

import random

Human_choice = int(input("Rock, Paper, Scissors! Choose 0, 1 or 2.\n"))
Comp_choice = random.randint(0,2)

if Human_choice == 0 and Comp_choice == 2:
    print(f"You Win!")
elif Comp_choice > Human_choice:
    if Comp_choice < 3:
        print(f"Computer Wins!")
    else:
        print("Invalid Input")
elif Comp_choice == Human_choice:
    print("You tied try again!")
else:
    print("Invalid input")

if Human_choice == 0:
    print(f"You chose Rock \n{rock}")
elif Human_choice == 1:
    print(f"You chose Paper \n{paper}")
elif Human_choice == 2:
    print(f"You chose Scissors \n {scissors}")
else:
    print("error")

if Comp_choice == 0:
    print(f"Computer chose Rock \n{rock}")
elif Comp_choice == 1:
    print(f"Computer chose Paper \n{paper}")
elif Comp_choice == 2:
    print(f"Computer chose Scissors \n {scissors}")
else:
    print("error")