import random

secret = random.randint(1 , 50)
tries = 0
print("I'm thinking of a number between  1 and 50..")

while True:
    guess = int(input("your guess: "))
    tries = tries + 1 
    if guess < secret:
        print("too low!")

    elif guess > secret:
         print("too high!")

    else:
        print(f"correct! you got it in {tries} tries")
        break