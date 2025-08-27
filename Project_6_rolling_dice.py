# OVER VIEW
# loop
# Ask: roll the dice
# if user enters y
# generate two random numbers and print them
# if user enters n
# print thank you message
# terminate 
# else
# print invalid choice


# import random

# while True:
#     choice = input("roll the dice?  (y/n): ")
#     if choice == 'y' or choice == 'Y':
#         die1 = random.randint(1,6)
#         die2 = random.randint(1,6)
#         print(f"{die1},{die2}")
#     elif choice == 'n':
#         print("thanks for using programme")
#         break
#     else:
#       print("enter valid option")



import random 

while True:
    choice = input("roll the dice? (y/n): ")
    if choice == "y" or choice == "Y":
        rolls = int(input("how many times you want to roll the die"))
        
        for i in range (rolls):
            die1 = random.randint(1,6)

            die2 = random.randint(1,6)
        print(f"Roll {i}: {die1},{die2}")
    elif choice.lower == "n":
         print("thanks for using programme")
    else:
        print("enter valid option (y/n)")