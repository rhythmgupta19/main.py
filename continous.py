# # the break statement enables a program to skip over a part of the code
# # a break statement terminates the very loop lies within.abs

# 1.
for i1 in range (1, 101):
    print(i1,end="rhythm ")
    if(i1==56):
        break
    else:
        print("lets get started")
print("loop is over")

# 2.
for i2 in range(20):
    print(i2,end="love")
    if(i2==18):
        break
    else:
        print("yahooo i got it")
        print("i am in the loop")

# 3.
for i3 in range(10):
    print(5*i3,end=" ")
    if(i3==8):
        break
    else:
        print("i am out of the loop")
        print("mai to chala gaya")
    
# 4.
for i4 in range (12000000):
    print(87*i4+45,end="i love my family so much")
    if (i4==100):
        break
    else:print("i love my friends also")
    print("i am unbestable to do this")

# # 5.
# i5 = 20
# while True:
#     print(i5)
#     i5 = i5 * 9
#     if(i5 < 10):
#         break

6.
for i in range (1 ,11):
    print("cheaking:",i)
    if i ==5:
        print("found 5,breaking the loop!")
        break
    print("not 5 ,keep...\n")

    print("loop is over")

# 7. password  attempts
correct_password = "rhythm1234"

while True:
    password = input("Enter your password: ")
    if password == correct_password:
        print("Access granted!")
        break
    else:
        print("Incorrect password, try again.")

# 8. looping through the breaking at a condition
fruits = ["apple", "banana", "cherry", "date", "elderberry"]
for fruit in fruits:
    if fruit == "cherry":
        print("Found cherry, breaking the loop!")
        break
    print(fruit)

# 9. using break in a number guessing game
# import random
# secret_number = random.randint (1,80)

# while True:
#     guess = int(input("Guess the secret number (1,80): "))
#     if guess == secret_number:
#         print("Congratulations! You've guessed the number.")
    #     break
    # else:
    #     print("Wrong guess, try again.")

# 10. using break in a nested loop
for i in range(5):
    for j in range(5):
        if i == 3 and j == 3:
            print("Breaking out of the nested loop at (3, 3)")
            break
        print(f"i: {i}, j: {j}")
    else:
        continue  # This will not execute because of the break in the inner loop
    break  # This will execute after the inner loop breaks

# 11. findin th efirst even number in a list
numbers = [1, 3, 7, 9, 12, 15]

for num in numbers:
    if num % 2 == 0:
        print(f"First even number is: {num}")
        break

# 12. breaking out of nested loops with a condition 
for i in range(3):
    for j in range(3):
        print(f"i={i}, j={j}")
        if j == 1:
            print("Breaking inner loop.")
            break


# continue statement 
# The continue statements skips the rest of teh loop
# statement and causes the next iteration to occur.



# 1
for i in range(15):
    print(2*i,end=" ")
    if(i==10):
        continue
    else:
        print(5*i+3)
        print("i am out of the loop")

# 2

for i in range(15):
    if(i==10):
       print("skip the itration")
    continue
print(5*i+3)

# 3.skip blankuser input
inputs = ["apple","", "banana"," ","mango"]

for items in inputs:
    if items.strip() == "":
        continue  # Skip empty strings
    print(f"Processing item: {items}")
    # strips() removes leading and trailing whitespace

# 4. skip specific items in a list.

languages  = ["Python", "Java", "C++", "JavaScript","brainfuck"]
for lang in languages:
    if lang == "brainfuck" or lang == "JavaScript":
        print(f"Skipping language: {lang}")
        continue  # Skip JavaScript
    print(f"Processing language: {lang}")

# 5. ignore negative numbers in a list

numbers = [10, -5, 8, -2, 0, 7]

for num in numbers:
    if num < 0:
        continue
    print(f"Positive or zero: {num}")

# 6. multiplesof 3 (fizzbuzz-lite)
# main.py

for i in range(1, 16):
    if i % 3 == 0:
        continue  # Skip multiples of 3
    print(i)

#  FOR WHILE LOOPS

# 1.skip even numbers in a while loop

i = 0
while i < 10:
    i += 1
    if i % 2 == 0:
        continue  # Skip even numbers
    print(f"Odd number: {i}")

# 2.iuser input skipping empty input

while True:
    user_input = input("Enter something (type 'exit' to quit): ")
    if user_input.lower() == "exit":
        print("Bye!")
        break
    if user_input.strip() == "":
        continue  # Skip if input is empty or just spaces
    print(f"You typed: {user_input}")

# 3. skip invalid data in numbers sum
# main.py

total = 0

while True:
    val = input("Enter a number (or 'done'): ")
    if val.lower() == "done":
        break
    if not val.isdigit():
        print("Invalid input. Skipping.")
        continue  # Skip non-numeric input
    total += int(val)

print(f"Total sum: {total}")
