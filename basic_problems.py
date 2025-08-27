# 1 Input a number and check if it's even or odd
a = int(input("Enter a number: "))
number = a
if number % 2 == 0:
    print("nuber is even")
else:
    print("number is odd")
 

# 2 LARGEST OF THREE NUMBERS.
b = int(input("enter the first number:"))
c = int(input("enter the second number:"))
d = int(input("enter the third number:"))
print("Largest is:",max(b,c,d))


# CHEAK PRIME NUMBER OR NOT.
n =int(input("enter a number"))
if  n <= 1:print("not a prime number")
else:
     for i in range(2,int(n**0.5)+1): # raising the number 0.5 in the same as taking its square root.
    # for i in range(2,int(math.sqrt(n))+1): # using math module to take square root.
            if i % n == 0:
               print("not a prime number")
               break
            else:
                 print("prime number")


# FACTORIAL OFTHE NUMBER.
n = int(input("enter thhe number"))
fact = 1
for i in range(1,n+1):
    fact = fact * i
    print("factorial of",n,"is",fact)
# Takes a number from you
# Multiplies all numbers from 1 to that number
# Gives you the factorial


# FIBONACCI SERIES.
n = int(input("howmany terms?"))
a,b = 0,1
for i in range(n):
    print(a, end = "")
    a,b = b,a+b