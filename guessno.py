"""Project 2 : The Perfect Guess
We are going to write a program that generates a random number and asks the user to
guess it.
If the player’s guess is higher than the actual number, the program displays “Lower
number please” .
Similarly, if the user’s guess is too low, the program prints “Higher number please” .
When the user guesses the correct number, the program displays the number of
guesses the player used to arrive at the number."""
import random
k=random.randint(1,100)
count=0
while True:
 n=int(input("Enter a number: "))
 count+=1
 if(n<k):
    print("Higher number please")
 elif(n>k):
    print("lower number please")
 else:
    print("correct guess")
    print(count)
