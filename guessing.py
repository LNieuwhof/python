import random

""" 
Generate a random number.
Ask the user to guess.
Tell them higher or lower.
Count the attempts
"""

generate_number = random.randint(1,10)

while True:

    guess = (int(input("Guess number :")))
    if guess == generate_number:
        print("Correct")
        break
    else:
        print("Wrong")
        if guess > generate_number:
            print("Number is lower")
        else:
            print("Number is higher")

   # print(generate_number)

    
