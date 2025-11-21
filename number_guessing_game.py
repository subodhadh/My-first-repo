import random

count=0
gen_num=random.randint(1,100)
while True:
 try:
  user=int(input("Enter any number between 1 and 100: "))
  count+=1
  if gen_num > user:
    print("Too low")
  elif gen_num < user:
    print("Too high")
  else:
    print("You guessed the number correctly")
    break
 except ValueError:
   print("Enter a valid input")

print(f"You have guessed the number correctly in {count} attempts")

if count<=5:
  print("You have guessed the number in less than or equal to 5 attempts so you have got 10 points")
elif count>5 and count<=10:
  print("You have guessed the number greater than 5 attemps so you have got only 5 points ")
else:
  print("Too many attempts , sorry you are out of the game")



 
