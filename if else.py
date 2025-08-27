a = int(input("enter your age"))
print("your age is :",a)
# conditional opearators
# >,<,>==,<==,==,!=
print(a>18)
print(a<=18)
print(a==18)
print(a!=18)
if(a>18):
    print("you can drive")
    print("yes you can")
    print("you are elegible")
else:
    print("you can not drive")
    print("you can not")
    print("you are not elegible")
# the space before print is called indentation which we are starting a block


b= input("enter your name")
print("your name is:",b)

if (b == "rhythm"):
    print("rhythm is genius")
    print("rhythm is a master")
else:
    print("rhythm is a good enough")
    print("rhythm is a nice guy")

c= int(input("enter your rool number"))
print ("your roll number is:",c)

if (c == 213 ):
    print("you can give exam")
    print("you are elegible")
else:
    print("you can not give exam")
    print("you are not elegible")

# d= int (input("what is date of birth"))
# print("your date of birth is:",d)

# if (d <= 19/10/2006):
#     print("you are adnot adult")
#     print("your are able to watch")
# else:
#     print(" you are not adult")
#     print("you are not able to watch")
#### you cant write this code like this beacuse it is trying to date string k=like 19/10/2006 into an int using int()

# 1from datetime import datetime
# dob_str = input("What is your date of birth (dd/mm/yyyy): ").strip().replace(")","")
# dob = datetime.strptime(dob_str, "dd/mm/yyyy")
# # convert string to date time objet

# # set comprison date

# cutoff_date = datetime(2006,10,19)
# print("Your date of birth is:", dob_str)

# if dob_str <= cutoff_date:
#     print("You are an adult")
#     print("You are able to watch")
# else:
#     print("You are not an adult")
#     print("You are not able to watch")
######## eroors are not solve at this

applePrice = 213
budget = 200
if (applePrice <= budget):
    print("aura,add 1 kg apple in the basket.")
else:
    print("alexa,do not add the apples in the cart.")