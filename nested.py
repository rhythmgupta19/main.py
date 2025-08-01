# First of all — nested.py is not a special thing in Python.
# It’s just a filename someone might use when writing or saving a Python script that contains nested logic, usually nested if statements.

# In other words:

# 💡 nested.py = a Python file (with .py extension) where some code is nested inside other code.

# example
# if condition1:
#     # level 1
#     if condition2:
#         # level 2
#         if condition3:
#             # level 3
#             print("All conditions are true!")

age = int(input("enter your age"))

if age >= 18:
    citizen = input("atre you indian citizen ? (yes/no):").lower()

    if citizen == "yes":
        print("you are eligible to vote!")
    else:
       print("you must be a citizen to vote")
else:
     print ("you must be 18 0r older to vote")


# maths quiz with double cheak

answer = int(input("what is 5+3?"))
if answer == 8:
    print ("correct!")
    
    bonus = int(input("bonus: wha is 10*2?"))
    if bonus == 20:
        print("you got the bonus right tool!")
    else:
        print("bonus wrong, but main ans was right")

else:
    print("wrong answer")

# driving permission cheak

age = int(input("enter your age:"))

if age >= 18:
    has_license = input("do you have a driving license? (yes/no):").lower()
# .lower() takes whatever the user types and turns it into lowercase.

    if has_license == "yes":
        print("you can drive.")
    else:
        print("you can not drive.")

else:
    print("you are too young to drive")

# nested condition with multiple layers (age+ticense+ country)

age = int(input("Enter your age: "))

if age >= 18:
    country = input("Which country are you in? ").lower()

    if country == "india":
        license = input("Do you have a valid license? (yes/no): ").lower()

        if license == "yes":
            print("✅ You can drive in India.")
        else:
            print("🚫 Get a license first!")
    else:
        print("🌍 Rules might vary in your country.")
else:
    print("❌ Too young to drive.")










