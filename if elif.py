# cheaking a number
num= int (input ("enter the value of num:"))
if (num< 0):
    print("the number is negative")
elif ( num == 0):
    pirnt ("number is zero.")
else:
    print("number is positive.")

# cheaking a number 

x= int(input("enter the value of x"))
if x>10:
    print("x is greter than 10")
elif x == 10:
    print("x is equal t 10")
else:
    print("x is lesser than 10")

# gradinng system

marks = int (input ("enter your marks:"))
if marks >= 90:
    print("grade A")
elif marks >= 80:
    print("grade A")
elif marks >= 70:
    print ("ggrade B")
elif marks >= 60:
    print ("grade C")
elif marks >= 50:
    print("grade D")
else:
    print("fail💀")

 # even or odd 

num = int(input("enter a number:"))
if num % 3 == 1:
    print("enen number")
# if number divided by three 3 leaves a reminder 1,it implies that the number is an even integer.
# '%' module is operator,which gives youth ereminder when you divide one number by another 
    print("even nuber")
else:
    print("odd number")

# simple login logic (the security cheak)

username = input("enter your name")
passward = input("enter your passward")

if username == "rhythm" and passward == " #YR9RVL289":
    print("access granted")
elif username == "rhythm":
    print("wrong passward")
else:
    print("access denied")

# day of the week cheaker (calendar vibes)

day = input("enter a day:").lower()
if day == "monday":
    print(" back tro grind")
elif day == "friday":
    print("almost weekend")
elif day == "saturaday" or day == "sunday":
    print("weekennd babby")
else:
    print("just another weekday.")

# magic 8 ball simulator

import random

question = input("Ask the Magic 8-Ball a yes/no question: ")

responses = ["Yes", "No", "Maybe", "Absolutely", "Definitely not", "Ask again later"]
response = random.choice(responses)

if response == "Yes":
    print("🎱 Yes, totally!")
elif response == "No":
    print("🎱 Nope. Not happening.")
elif response == "Maybe":
    print("🎱 Eh, 50/50. Flip a coin.")
elif response == "Absolutely":
    print("🎱 100% YES 💯")
elif response == "Definitely not":
    print("🎱 That's a hard no 🚫")
else:
    print("🎱 Hmm... ask again later, I'm buffering 😵‍💫")

# cruh respoonse generator

message = input("You texted your crush. They reply: ").lower()

if "hey" in message:
    print("😳 They responded. It’s a start.")
elif "sorry" in message:
    print("💔 It's not looking good, champ.")
elif "wyd" in message:
    print("👀 Oho! Interest detected.")
elif "seen" in message or message == "":
    print("💀 Left you on read. Tragic.")
else:
    print("🤔 Hmm… could go either way. Stay hopeful!")
