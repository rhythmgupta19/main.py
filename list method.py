# list.sort = this method sorts the list in acending order.The original list is updated
lst = [1,2,34,"rhythm",True]
print(lst)

#1 append method 
# by using this method we can add an element to the end of the list.
# append takes ony one argument and adds it to the end of the list.


lst.append("new")
print(lst)

lst.append("insert")
print(lst)

lst.append(True)
print(lst)

#2 list.sort
# this methods set hte list in accending orders.the original list is updated.
# only integer value can arranrge in ascending order.


lst2 = [34,65,12,56,4,5,6,7,3345,]

lst2.sort()
print (lst2)

# if we want to sort in descending order then we can use reverse=True.
lst2.sort(reverse=True)
print(lst2)   #decending order.

colors = ["red","green","blue","yellow","black"]
colors.sort()
print(colors)  #arrange in alphabetical order.

Friends = ["rhythm","shourh","shivansh","raunak","rudra","shreya","saranshi","abhimanyu"]
Friends.sort()
print(Friends)  #arrange in alphabetical order.


#3 reverse method.
# this method reverses the order of the list.

lst3 = [1,2,345,45,5,6,754,8,79]
lst3.reverse()
print(lst3)

colors = ["red","green","blue","yellow","black"]
colors.reverse()
print(colors)  #reverse the order of the list.

Friends = ["rhythm","shoury","shivansh","raunak","rudra","shreya","saranshi","abhimanyu"]
Friends.reverse()
print(Friends)

#4 index method.
# this method returns the index of the first occurrence of the specified value.

lst4 = [1,2,345,45,5,6,754,8,79]
# lst4.index(5)
print(lst4.index(5))  
print(lst4.index(6))
print(lst4.index(1))
print(lst4.index(79))
print(lst4.index(754))

lst5 = [434,55,34,223,65,34,55,665]
print(lst5.index(55))
print(lst5.index(34))
print(lst5.index(223))
print(lst5.index(434))
print(lst5.index(665))

colors = ["red","green","blue","yellow","black"]
print(colors.index("green"))
print(colors.index("blue"))
print(colors.index("red"))
print(colors.index("yellow"))

Friends = ["rhythm","shoury","shivansh","raunak","rudra","shreya","saranshi","abhimanyu"]
print(Friends.index("shreya"))
print(Friends.index("rhythm"))
print(Friends.index("shivansh"))

#5 count method.
# return the count of the number of items with the given value.

lst6 = [1,2,345,1,45,5,6,5,6,5,5,754,8,79]
print(lst6.count(5))  #count the number of 5 in the list.
print(lst6.count(6)) 
print(lst6.count(1)) 

family = ["father","mother","brother","sister","father","mother","brother","father"]
print(family.count("father"))  #count the 
print(family.count("mother"))  

#6 copy method.
# this method returns a shallow copy of the list.

lst7 = [1,2,34,5,6,7,8,9]
lst8 = lst7.copy()  #copy the list.
print(lst8)

# m = lst7
# print(m)  dont use this 
# method because it will not create a new list, it will just create a reference to the original list.

#7 insert method.
# this method inserts an element at the specified position in the list.

lst9 = [1,2,34,5,6,7,8,9]
lst9.insert(1,"rhythm")
print(lst9)
lst9.insert(3,"shoury")
print(lst9)
lst9.insert(5,"shivansh")
print(lst9)
lst9.insert(7,"raunak")
print(lst9)
lst9.insert(9,"rudra")
print(lst9)


#8 extend method.
# this methods adds an entire list or any other collection data type (set,touple,dictionary)to the existing list.

colors = ["red","green","blue","yellow","black"]
new_colors = ["white","pink","purple"]
colors.extend(new_colors)
print(colors)

friends = ["rhythm","shoury","shivansh","raunak","rudra","shreya","saranshi","abhimanyu"]
new_friends = ["aman","rohan","sahil"]
friends.extend(new_friends)
print(friends)

# concatenating two list :
# youcan simplyfy concatenate two lists using the + operator.

city = ["delhi","mumbai","banglore"]
# concatenating two lists using the + operator.
city2 = ["chennai","kolkata","hyderabad"]    
print(city + city2) 

house = ["house1","house2","house3"]
house2 = ["house4","house5","house6"]
print(house + house2)


