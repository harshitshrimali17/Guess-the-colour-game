import random

colours = ["red","blue","green","orange","yellow","purple","white","black"]

secrect_colour = random.choice(colours)

print("WELCOME TO THE GUESS THE COLOUR GAME!!!")
print("Guess the colour selected by computer")
print("Available colours : ",colours)

attempts = 3
while attempts>0:
     guess = input("enter your guess:").lower()
     if guess == secrect_colour:
      print("Correct! you won")
      break
     else:
      attempts -=1
      print("X Wrong Answer!")
    
      if attempts>0:
       print("Chance Remaining:",attempts)

if attempts ==0:
   print("GAME OVER!!!")
   print("The Correct colour was:",secrect_colour)