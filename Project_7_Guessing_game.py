#Generate a random number
# loop
 # Ask user to make a guess
#  if not valid number
#     print an error
#  if number < guess
#     print too low 
# if number > guess
#     print too high
# else
#  print well done

# Both code is working properly there  is an problem in running in vs code. 

# import random

# number_to_guess = random.randint(1,100)
# while True:
#   try:
#       guess= int(input("enter the number btw 1 and 100 "))
     
#       if guess < number_to_guess:
#           print("too low!")
#       elif guess > number_to_guess:
#           print("Too high!")
#       else:
#           print("congratulations you guess the  number")
#           break
#   except ValueError:
#     print("enter the valid number")


import random

number_to_guess = random.randint(1, 100)
attempts = 0   # counter to track number of guesses

print("🎯 Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100... can you guess it?")

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1   # increase attempt count each time

        if guess < number_to_guess:
            print("Too low!")
        elif guess > number_to_guess:
            print("Too high!")
        else:
            print(f"🎉 Congratulations! You guessed the number {number_to_guess} in {attempts} attempts.")
            break

    except ValueError:
        print("⚠ Please enter a valid number.")