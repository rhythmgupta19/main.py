# RECURSION IN PYTHON :-
# Recursion is the proess of somethng in terms of itself,or when a funcyion call itself in oreder to solve the problems
# Recursion is a programming technque where a function solves a problem by breaking it into smaller sub-problems
#of the same type,and call itself to solve the problems.
# A physical world example would be to place tw parallel mirrors facing eachother.
# Any object in btwthem would be reflected recursively.

# In python, we know that a function call other functiond.It is even possible for thr funtion to call itself.These type of construct are termed as recursive functions

# factorial(10) = 10*9*8*7*6*5*4*3*2*1
# factorial(9) = 9*8*7*6*5*4*3*2*1
# factorial(8) = 8*7*6*5*4*3*2*1
# factorial(7) = 7*6*5*4*3*2*1
# factorial(6) = 6*5*4*3*2*1
# factorial(5) = 5*4*3*2*1
# factorial(4) = 4*3*2*1

# we can print this like:-
# factorial(10) = 10 * factorial(9)

# BASIC STRUCTURE OF RECURSION
# def recursive_function():
#     if base_case:
#         return result
#     else:
#         return
# recursive_function(modified_input)


#1 factorial (the og recursion example)
def factorial(n):
    if(n == 0 or n == 1):
        return 1
    else:
        return n * factorial(n-1)

print(factorial(99))
print(factorial(6))
print(factorial(5))
print(factorial(4))


#2 FIBONACCI SERIES
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

for i in range(10):
    print(f"fibonacci{i} =",fibonacci(i))

for i in range(20):
    print(f"fibonacci{i} = ",fibonacci(i))

#3 SUM OF DIGIT
def sum_of_digit(n):
    if n == 0:
        return 0
    return n % 10 + sum_of_digit(n//10)
print("sum of digit of 123456789:",sum_of_digit(123456789))
# Breaks down a number by peeling off the last digit (n % 10) and adds it.
# n // 10 drops the last digit and passes the rest back in.



#4 REVERSE A STRING 
def reverse_string(s):
    if len(s) == 0:
        return(s)
    return reverse_string(s[1:]) + s[0]
    if len(s) == 1:
        return reverse_string(s[2:]) + s[0]
    if len(s) == 2:
        return reverse_string(s[3:]) + s[0]
print("Reverse string;", reverse_string("recursion"))
# Take the first letter, throw it to the end after reversing the rest of the string.
# s[1:] is the rest of the string.
# It keeps chopping the string until it’s empty (base case), then rebuilds it in reverse.


#5 POWER FUNCTION(X^N):
def power(x,n):
    if n == 0:
        return 1 
    return x * power(x,n - 1)
print("2^5 =",power(2,5))
print("34^983 = ",power(34,983))
print("9876^983 = ",power(9876,983))
# Classic math: x^n = x * x^(n-1)
# Base case: any number to the power of 0 is 1.
# Keeps multiplying until power becomes zero.

#6  CHEAK PALINDROME
def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])
print("Is 'madam' a palindrome?", is_palindrome("madam"))
print("Is 'rhythm' a palindrome?", is_palindrome("rhythm"))
print("Is 'lalal' a palindrome?", is_palindrome("lala"))

# A string is a palindrome if its first and last characters match and the rest in-between is also a palindrome.
# s[1:-1] removes the first and last characters each time.


#7 SUM OF A LIST
def sum_list(lst):
    if len(lst) == 0:
      return 0
    else:
      return lst[0] + sum_list(lst[1:])
print(sum_list([1,2,3,4,5,6,7,8,9]))
print(sum_list([98,87,76,65,54,43,32,21]))
print(sum_list([]))