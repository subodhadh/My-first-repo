# def check():
#     a=int(input("Enter any number"))
#     if is_even(a):
#         print("The number is even")
#     else:
#         print("The number is odd")

# def is_even(n):
#     if n%2==0:
#      return True
#     else:
#        return False

# check()



# dict={
#    "smart":"Sarad",
#    "wise":"Sudip",
#    "humble":"Subodh",
#    "hardworking":"Madhu"
# }
# print(dict["wise"])

# for i in dict:
#     print(dict)

import random

cards = ["jack", "queen", "king"]
random.shuffle(cards)
for card in cards:
    print(card)