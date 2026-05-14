import random

def random_guess():
    number = random.randint(1 , 50)
    attemps = 0


    print("I have locked the result")


    while True:
        guess =  int(input("Enter Guess :"))
        attemps = attemps +1

        if guess < number:
            print("Guess Higher")

        elif guess > number:
            print("Guess lower")  

        else:
            print("Correct")
            break



random_guess()       
                  