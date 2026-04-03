import random
secret=random.randint(1,15)
print("I am thinking of a number between 1 and 15")
for i in range(1,6):
    guess=int(input("enter your guess: "))
    if guess>secret:
        print("your guess is too high")
    elif guess<secret:
        print("your guess is too low")
    else:
        break
if guess==secret:
        print("congratulations! you guessed the correct number in",i,"guesses")
else:
        print("sorry! you have used all 5 guesses. the correct number was",str(secret))
