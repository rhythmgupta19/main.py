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