# # list = list are the order collection of data time.
# # they atore multiple items in single variable.
# # list items are separatedby commas an denclosed in square brackets[].
# # lists are changable meaning we can alter them after creation.

lst1  = [1,2,3,4,5,6,7,89,]
# print (type(lst1))
# print(lst1)
# print(lst1[2])
# print(lst1[3])
# print(lst1[4])
# print(lst1[5])
# print(lst1[6])

lst2 = ["rhythm","shivansh","shoury","Raunak","shivam","sagar","rishabh","rohit"]
# print(type(lst2))
# print(lst2)
# print(lst1[0])
# print(lst1[2])
# print(lst1[1])

lst3 = ["Red","green","blue","orange","purple","skyblue","voilet","indigo"]
# print(type(lst3))
# print(lst3)
# print(lst1[4])
# print(lst1[3])
# print(lst1[2])
# print(lst1[1])
# print(lst1[0])

lst4 = [1,2,3,"Rhythm","shreya",True,34,.988,"urban"]
# print(type(lst4))
# print(lst4)
# print(lst1[6])
# print(lst1[3])
# print(lst1[4])
# print(lst1[5])
# print(lst1[1])

# # list index =each item in a list has its own unique index with the squre bracket syntsx[]
# # positive indexing = as we have seen the items have index,as such we can access items using these indexes.
# # negative indexing = similar to positive indexing negative indexing is also used to access items, but th e end of the list.
# # The last item has index,second last item has index,third last items has index and so on.

# # nagative indexing 

# print(lst4[-1]) 
# print(lst4[-2])
# print(lst4[-3])
# print(lst4[-4])
# print(lst4[-5])
# print(lst4[-6])
# print(lst4[-7])

# print(lst3[-1]) 
# print(lst3[-2])
# print(lst3[-3])
# print(lst3[-4])
# print(lst3[-5])
# print(lst3[-6])
# print(lst3[-7])


# print(lst2[-1]) 
# print(lst2[-2])
# print(lst2[-3])
# print(lst2[-4])
# print(lst2[-5])
# print(lst2[-6])
# print(lst2[-7])


# print(lst1[-1]) 
# print(lst1[-2])
# print(lst1[-3])
# print(lst1[-4])
# print(lst1[-5])
# print(lst1[-6])
# print(lst1[-7])

# # positive indexing.

# print(lst3[len(lst3)-3])
# print(lst3[len(lst3)-4])
# print(lst3[len(lst3)-1])
# print(lst3[len(lst3)-5])
# print(lst3[len(lst3)-6])

# print(lst2[len(lst3)-3])
# print(lst2[len(lst3)-4])
# print(lst2[len(lst3)-1])
# print(lst2[len(lst3)-5])
# print(lst2[len(lst3)-6])

# print(lst1[len(lst3)-3])
# print(lst1[len(lst3)-4])
# print(lst1[len(lst3)-1])
# print(lst1[len(lst3)-5])
# print(lst1[len(lst3)-6])

# print(lst4[len(lst3)-3])
# print(lst4[len(lst3)-4])
# print(lst4[len(lst3)-1])
# print(lst4[len(lst3)-5])
# print(lst4[len(lst3)-6])
# # print(lst4[8-6]) positive index

if 2 in lst4:
    print("yes")
else:
    print("no")

if "Rhythm" in lst4:
    print("rhythm is present in both list")
else:
    print("rhythm is not present in both list")

if "shreya" in lst3:
    print("shreya is present in lst")
else:
    print("you have to do it")

if "thm" in "Rhythm":
    print("we can find substring in string")
else:   
    print("we can not find substring in string")

if "gree" in "green":
    print("we can find substring in string")
else:
    print

if "beer" in "orange":
    print("we can find substring in string")
else:
    print("we can not find substring in string")

if "blue" in "orange":
    print("we can find substring in string")
else:
    print("we can not find substring in string")

# same thing applies for strings as well!
# if "rhyt"in rhythm:
    # print("we can find substring in string")

# Range of index:
# You can print a range of list items by specifying a start index and an end index.
# where do you want to start and where do you want to end.
# The range of index is specified by the first index being included and the second index being excluded.

# note jump index is optional, if you do not specify it, it will be 1 by default.

print(lst4)
print(lst1[1:-2]) #len of list1-2
print(lst4[:])  #jump index is by default 1
print(lst4[1:4:2])   #jump index is 2
print(lst4[1:6:3])   #jump index is 3
print(lst4[1:6:4])   #jump index is 4   
print(lst4[1:6:5])   #jump index is 5
print(lst4[1:6:6])   #jump index is 6
print(lst4[1:6:7])   #jump index is 7
print(lst4[1:6:8])   #jump index is 8
print(lst4[1:6:9])   #jump index is 9

animals = ["cat","dog","rabbit","elephant","tiger","lion","zebra"]
print(animals[1:5])  # prints from index 1 to index 4
print(animals[2:])   # prints from index 2 to the end of the list
print(animals[:3])   # prints from the start of the list to index 2
print(animals[::2])  # prints every second item in the list
print(animals[1:5:2])  # prints from index 1 to index 4 with a step of 2
print(animals[::3])  # prints every third item in the list
print(animals[1:6:4])  # prints from index 1 to index 5 with a step of 4
print(animals[1:6:5])  # prints from index 1 to index 5 with a step of 5
print(animals[1:6:6])  # prints from index 1 to index 5 with a step of 6

# list comprehension.
# list comprehension are used for creating new lists from other 
# iterables like lists,touple,dictionary,set,and even in arrays and strings.

lstA = [i for i in range(10)]
print(lstA)

lstB = [i for i in range(10) if i % 2 == 0]
print(lstB)

lstC = [i for i in range(10) if i % 2 != 0]
print(lstC)

lstD = [i for i in range(10) if i % 2 == 0 if i > 5]
print(lstD)

lstE = [i for i in range(10) if i % 2 != 0 if i < 5]
print(lstE)

lstF = [i for i in range(10) if i % 2 == 0 if i < 5]
print(lstF)

lstG = [i for i in range(10) if i % 2 != 0 if i > 5]
print(lstG)

lstH = [i for i in range(10) if i % 2 == 0 if i > 5 if i < 8]
print(lstH)

lstI = [i for i in range(10) if i % 2 != 0 if i < 5 if i > 2]
print(lstI)

lstJ = [i*i for i in range(100) if i % 2 == 0]
print(lstJ)