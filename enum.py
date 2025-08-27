#  The enumerate function is built in function in python  that allows you to loop over sequences(such  as loop,tuple,string) and get the index and value of eah element in the sequences the same time.
#1
marks = [12,45,76,90,56,99]
index = 0
for mark in (marks):
    print(mark)
    if index == 3:
        print("Rhythm , great job")
    index += 1


# This code is similar but only one word can change whole output
#  Here we are printing the whole list instead of each element
# Change = print(marks)
#     marks = [12,45,76,90,56,99]
# index = 0
# for mark in (marks):
#     print(marks)
#     if index == 3:
#         print("Rhythm , great job")
#     index += 1
    
#2
# NOW ENUMERATE function comes in handy
# By using ENUM function we can write this code like this

marks = [12,45,76,90,56,99]
for index, mark in enumerate(marks):
    print(mark)
    if index == 3:
        print("Rhythm , great job")
    
#3 Basic list with enumerate

fruits = ["apple","banana","mango","grapes","orange","kiwi"]
for index,fruit in enumerate(fruits):
    print(fruit)
    if index == 4:
       print(index ,"i love this fruit",fruit)
   
# As we can see, the enum function returns tuple containing the index and value of each element in the sequences.
# We can use for loop to unpack these tuple and assign them to variable,as in this example.

#4 Start index from 1

fruits = ["apple","banana","mango","grapes","orange","kiwi"]
for index,fruit in enumerate(fruits,start = 1):
    print(index,fruit)


#5 Enumerate a string

word = "Python"
for index,letter in enumerate(word):
    print(index,letter)


#6 Using enumerate with zip
names = ["Rhythm","Raunak","Shivansh"]
ages = [18,19,20]
for i,(n,a) in enumerate(zip(names,ages)):
    print(i,n,a)


#7 Enumerate dictionary keys

data = {"a": 100, "b": 200, "c": 300}
for i, key in enumerate(data):
    print(i, key, data[key])


# 8. Enumerate over file lines
with open("sample.txt", "w") as f:
    f.write("line1\nline2\nline3\n")

with open("sample.txt", "r") as f:
    for i, line in enumerate(f, start=1):
        print(i, line.strip())


# 10. Convert enumerate to list/tuple
letters = ["a", "b", "c"]
print(list(enumerate(letters)))   # [(0, 'a'), (1, 'b'), (2, 'c')]
print(tuple(enumerate(letters, start=5)))  # ((5, 'a'), (6, 'b'), (7, 'c'))
