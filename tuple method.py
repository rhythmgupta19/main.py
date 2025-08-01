# manuipulate tuple
# tuples are imutable,hence 
# if you want to add.remove or change tuple items,then
# perform  operations on that list and convert it back to tuple.

countries = ("spain",'india',"america","russia","nepal")
temp = list(countries)

print(temp)
temp.append("rhythm")     #add items
temp.append("myamaar")
temp.append("japan")
temp.append(3.455)

temp[3] = "rhythm"       #change items
temp[4] = "shreya"
temp[5] = "friends"
temp[6] = 191512102006

temp.pop(0)        #remove items
temp.pop(2)
temp.pop(4)
countries = tuple(temp)
print(countries)

# we convert the tuple into a list,manipulates items of the list using list method,thenconvert list back to tuple
# we can directly concatenate two tuples without coverting them into list

people = ("rhyrhm","ravi","shiva","ram","prashant","raunak")

world = countries + people
print(world)

# count method 
#  the count method of tuple returns the number of times the given elements apear in the tuple.

tuple2 = (1,2,3,4,5,6,1,3,78778,55,54,1,3,1,55,76,3,554,8,72,2,3,4,5)
print(tuple2.count(1))
print(tuple2.count(3))
print(tuple2.count(4))
print(tuple2.count(554))

# index method
# th eindex method returns the first occurence of the given element from the tuple

print(tuple2.index(3))
print(tuple2.index(1))
print(tuple2.index(554))
print(tuple2.index(4))
print(tuple2.index(55))


print(tuple2.index(3,4,10))
print(tuple2.index(1,2,8))    # element in between
print(tuple2.index(55,0,11))

print(len(tuple2))
print(type(tuple2))









