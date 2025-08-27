<<<<<<< HEAD
# As the name suggest,while loop execute statements while the condition is true.
# As soon as the condition become false,the interpreter comes out of the while loop
#  while loop is nothing but a conditional loop.
=======
# As th ename suggest,while loop execute statements while the condition is true.
# As soon as the condition become false,the interpriter comes out of the while loop
#  while loop is nothng but a conditional loop.
>>>>>>> c7bd4d9 (Added .gitignore to ignore VS Code settings)

# 1.
count = 1
while count <= 5:
    print("hello world")
    count += 1
<<<<<<< HEAD
    
=======
>>>>>>> c7bd4d9 (Added .gitignore to ignore VS Code settings)
# 2
count = 18
while count <= 20:
    print("rhythm is not yet 20")
    count += 1
<<<<<<< HEAD

# 3.
time_left = 5
while time_left > 0:
    print(time_left,"second left")
time_left -= 1
print("time is up")

=======
# 3.
# time_left = 5
# while time_left > 0:
#     print(time_left,"second left")
# time_left -= 1
# print("time is up")
>>>>>>> c7bd4d9 (Added .gitignore to ignore VS Code settings)

# 4.
# i = int(input("enter the value"))
# while i <= 56:
#     i = int(input("enter the number"))
#     print(i)

print("game over")

# 5.infinite loop
<<<<<<< HEAD
# count = 99
# while count > 0:
#     print(count)
#     count = count+1      
=======
count = 99
while count > 0:
    print(count)
    count = count+1      
>>>>>>> c7bd4d9 (Added .gitignore to ignore VS Code settings)

#  5.
count = 99
while count > 0:
    print(count)
    count = count-1    

# ELSE WITH WHILE LOOP
# We can us ethe else statement with while loop.
# essenntialy what the else statement  does is tat as soon as while loop condition
# become false, the else statement will be executed.

# 6.
count = 30
while count >= 0:
    print( count)
    count =count -1
else:
    print("iam practising else with while loop")

# 7.
y = 5
while y >=0:
    print(y)
    y = y -1
else:
    print("else statement")
    print("while loop is over")

# 8.repeat until user says "stop"
user_input =""
while user_input != "stop":
    user_input = input("type 'stop' to exit:")

# 9.loop until a condn is met
number = 1
while number < 100:
    number *= 2
    print(number)

# # 10.infinite loop
# while True:
#     print("this will go forever... unless you use break!")
#     break #good idea to break it some where

# # 11.use with lists
numbers = [1,2,3,4,5,6,7]
i = 0
while i < len(numbers):
    print(numbers[i])
    i += 1

# 12.even numbers only
n = 2 
while n <= 40:
    n += 2

# 13.pasward retry system
password = "rhythm1910"
attempt = ""
while attempt != password:
    attempt = input("enter password")
print('access granted.')

# 14.random number guessing game
import random
target = random.randint(1, 10)
guess = 0

while guess != target:
    guess = int(input("Guess a number between 1 and 10: "))

print("You got it!")

# 15.sum untill user type 0
total = 0
num = int(input("Enter a number (0 to stop): "))

while num != 0:
    total += num
    num = int(input("Enter a number (0 to stop): "))

print(f"Total sum: {total}")

# 16. loop through a list with index
names = ["rhythm","aalex","jordan"]
i = 0
while i < len(names):
    print(names[i])
    i += 1








