import random

emojis={
    'r':'🪨',
    'p':'📄',
    's':'✂️'

}
choices=('r','p','s')
while True:
 user_choice=input("Enter rock , papper or scissors (r/p/s)")
 if user_choice not in choices:
    print("Invalid choice, choose again")

 computer_choice=random.choice(choices)

 print(f"Your choice", emojis[user_choice])
 print(f"Computer choice",emojis[computer_choice])

 if user_choice=='r' and computer_choice=='s' or user_choice=='p' and computer_choice=='r' or user_choice=='s' and computer_choice=='p':
    print("You won the game")
 else:
    print("Computer won the game")

 again_play=input("Do you again want to play the game?(Y/N)").lower()
 if again_play=='n':
    break

