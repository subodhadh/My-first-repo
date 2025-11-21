import random

count=0
while True:
 user=input("Do you want to roll the dice?(Y/N)").lower()
 if user== 'y':
    count=count+1
    dice1=random.randint(1,6)
    dice2=random.randint(1,6)
    print("user1=", dice1)
    print("user2=", dice2)
    if dice1 > dice2:
        print("The winner is user one")
    else:
        print("The winner is user two")
 elif user=='n':
    print("Its okay, you didnot want to play the game")
    break
 else:
    print("Invalid choice")
    break
print(f"You have played the game {count} times")

    