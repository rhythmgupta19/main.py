# sometimes programmer wants toexcute a group of codes certain number of times,
# this  can be done using loops.based on this loops.
# loops are further classified into two types
# 1. for loop
# 2.while loop

# 1.for loops can iterate over a sequence of iterable objects in pyhon.
# iterating over sequence is nothihng but iterating over strings,lists,tuple,stes
# and dictionary

# 1.
name ="rhythm"
for y in name:
  print(y)
  if (y == "t"):
    print("this is something else!")
# it print after "t"

# 2.
fruits = ("mango","banana","grapes","papaya")
for fruit in fruits:
  print(fruit)
  for r in fruit:
    print(r)

# 3.
students = ["rhythm","rohit","rudra","shivansh","shoury"]
for student in students:
   print (student)
   for r in student:
    print(r)
    if (r   == "r" in students):
        print (i)

# "RANGE FUNCTION"

# when if we dont want to iterate over a sequence ?
# what if we want to iterate over a range of numbers?
# in such cases we can use range function

# 4.
for r in range(10):
    print(r)

# 5.
for r in range(1,10):
    print(r)

# 6.
# for r in range (1,100001):
#     print(r)

# 7.
for r in range (2,78):
    print(r+4)

# 8.
# count from 5 to 1
count = 5
while count > 0:
    print(count)
    count -= 1

# 9.
numbers = {12,23,34,34,5,34,3,4,3,444,3,443,4}
for index,num in enumerate(numbers):
    print(f"index {index} has value {num}")

# 10.
for char in "hello":
    print(char)
        
# 11.
student = {"name":"rhythm","age":18,"grade":"A+"}
for key, value in student.items():
    print(f"{key} : {value}")

# nested for loop
# 12.
for s in range (1,9):
   for r in range (1,5):
        print(f"{s}*{r} = {s*r}")

# 13.
for i in range (1,10):
    if i ==6:
        continue
    print(i)

# 14.
for i in range(1,46):
    if i == 24:
         break
print(i)

for i in range (8):
    if i == 4:
        continue
    print(i)

for i in range (2,12):
    for j in range (1,11):
        print(f"{i} * {j} = {i*j}")
        print()

num = int(input("enter a number to print its multiplication table:"))
for i in range(1,111):
    print(f" {num}*{i} = {num*i}")


num = int(input("enter the value for division:"))
for i in range (10,20):
    print(f"{num}/{i} = {num/i}")

num = int(input("enter the number for division:"))
for r in range (1,1000):
    print(f"{num}/{r} = {num/r}")

num = int(input("enter the number for addition:"))
for s in range (2, 2000):
    print(f"{num}+{s} = {num+s}")

num = int(input("print the number to subtract:"))
for s in range (3,3000):
    print(f"{num}-{s} = {num-s}")

person = {"name": "rhythm","age":21,"city":"somewhere"}
for key,value in person.items():
    print(f"{key}:{value}")


































