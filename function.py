# A function is a block of cvode that performs a specific task whenever it is called
# in bigger programs,where we have large amount of code, it is advisable to create or use
# exesting functions that make the program flow organized and next.

# there are two types of functions:
# 1. built-in functions: these are functions that are already defined in python
# 2. user-defined functions: these are functions that are defined by the user,this is written by using "def"

# 1.this is the function to calculate mean
def calculateGmean(a,b):
    mean = (a*b)/(a+b)    
    print(mean)

# 2.this is the function for if else
def isGreater(a,b):
    if(a >b):
        print("first number is greter")
    else:
        print("second number is greter")


a = 10
b = 20
# gmean = (a*b)/(a+b)
# print(gmean)
if (a>b):
    print("first number is greter")
else:
    print("second num ber is greter")
calculateGmean(a,b)

r = 19
s = 15
if (r>s):
    print("first number is greter")
else:
    print("second num ber is greter")
# gmean = (r*s)/(r+s)
# print(gmean)
calculateGmean(r,s)

f = 92933.03
g= 38485.039
if (f>g):
    print("first number is greter")
else:
    print("second num ber is greter")
# gmean = (f*g)/(f+g)
# print(gmean)
calculateGmean(f,g)

t = 2848*282
s = 2848+282
# gmean = (t*s)/(t+s)
# print(gmean)
isGreater(t,s)
calculateGmean(t,s)

k = 10849*8228
l = 10849-8228
# gmean = (k*l)/(k+l)
# print(gmean)
isGreater(k,l)
calculateGmean(k,l)

# 3. this is the function to calculate mean
def calculateMean(a, b):
    mean = (a //b) + (a % b)
    print(mean)

# 4.
def main(a,b):
    result = (a+b)
    print("Welcome to the calculator!")
    print(result)

#  5.
def add(a, b):
    add = (a + b)
    print(add)

# 6.pass means that i write this fun another time
def isLesser(a,b):
    if(a<b):
        print("first number is lesser than second number")
    else:
        print("second is lesser")

#  7.
def greet_user (name):
    print(f"hello,{name}!")
# def main():
#     user = input("enter your name:")
#     print(greet_user(user))

# 8.
def average (a,b,):
    average = (a+b)/2
    print(average)




e = 10
z = 20
# mean = (e // z) + (e % z)
# print(mean)
average(e,z)
isGreater(e,z)
calculateGmean(e,z)
calculateMean(e, z)
isLesser(e,z)
main(e,z)
add(e,z)

x = 90
y = 15
add(x,y)
main(x,y)
average(x,y)
calculateMean(x, y)
isGreater(x,y)
calculateGmean(x,y)
isLesser(x,y)


















