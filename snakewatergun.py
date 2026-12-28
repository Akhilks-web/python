import random
you=input("Enter your choice:'s','w' or 'g'")
comp=random.choice(['s','w','g'])
if(you==comp):
 print("Draw")
elif(you == 's' and comp == 'w') or (you == 'w' and comp == 'g') or (you == 'g' and comp == 's'):
 print(comp)
 print("You Win")
else:
 print("You lose")