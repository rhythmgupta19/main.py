# Sets are the unordered collection of data items.They store
# multiple line string items in single variable.Set items are separated
# by commas and enclosed in {} curly braces. Sets are unchangable,meanimg you can not cn=hange items of the set once created.
# Sets do not contain duplicate items.

# set = {1,2,5,3,2,3}
# print(set)

# info = {"rhythm",18,True,5.10,"male",18}
# print(info)

# set2 = {True,"rhythm",12,12,4,5,6,6,}
# print(set2)
 
# rhythm = set()
# print(type(rhythm))

# for value in set2:
#     print(value)

# for value in info:
#     print(info)


                    #  METHODS

#UNION():-
# The union and update methods print all items that are present in two sets.
# The union method returns a new xet whereas update method adds item into the existing set from another set.

s1 = {1,2,3,4,5,6}
s2 = {1,2,3,5,8,9}
print(s1.union(s2))
print(s1,s2)
s1.update(s2)
print(s1,s2)

country = {"india","berlin","tokyo","japan","china","bhopa","usa"}
cities = {"delhi","banglore","madrid","manchester","india","bhopal"}
rhythm = country.union(cities)
print(rhythm)

#INTERSECTION METHOD:-
# The intersection() and intersection_update methods print only items that are similar to both set. 
# the interection method() returns a new set whereas intersection_update() method updates into the existing set from the another set. 

aura = country.intersection(cities)
print(aura)

asus = country.intersection_update(cities)
print(asus)

# SYMMETRIC_DIFFERENCE AND SYMMETRIC DIFFERENCE UPDATE:-
# The symmetric and symmetric difference update methods print only items that are only not similar to the set. 
# the symmetric difference method returns a new set whereas symmetric difference update() method updates into the existing set from another set. 

core = cities.symmetric_difference(country)
print(core)

allow = cities.difference(country)
print(allow)

# ISDISJOINT():-
# This isdisjoint method cheaks if items of the given set are present inanother set. 
# This method returns False if items are present,else itreturn True. 

# ISSUPERSET():
# The issuperset() cheaks if all the items of prticular set are presentin the original set. 
# It returns True if all the items are present,else it return false. 

print(cities.isdisjoint(country))

print(cities.issuperset(country))

#REMOVE()/ DISCARD()
# we can use remove() and discard() method to remove items from list. 
# THE MAIN DIFFERENCE BETWEEN THE REOVE AND DISCARD IS THAT,IF WE TRY TO DELET AN ITEM WHICH IS NOT
# PRESENT IN SET,THEN REMOVE() RAISES AN ERROR,WHEREAS DISCARD() DOES NOT RAISE ANY ERROR. 

cities.remove("bhopal")
print(cities)

# cities.remove("rewa")    it shows an error because rewa is not present in cities
# print(cities)

cities.discard("bhopal")
print(cities)

# POP METHOD
# THIS METHOD REMOVES THE LAST ITEM FROM THE SET BUT THE CATCH IS THAT WE DONTKNOW WHICH ITEMS
# GET POPPED AS SET AREUNORDERED.HOWEVER,YOU CAN ACCESS THE POPPED ITEMS IF YOU ASSIGN THE POP METHOD TO A VARIABLE. 

#DEL METHOD:-
# DEL IS NOT A METHOD IT IS A KEY THAT DELETS THE SET ENTIRELY. 

items = cities.pop()
print(items)

evil = cities.pop()
print(evil)

del cities

my_set = {1,2,3,4}
my_set.add(.98)
print(my_set)