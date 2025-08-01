# tuples are ordered collection od data items.They store multiple lines inn a single
# variable.Touple items are separated by commas and enclosed within round brackets ().
# tuples are unchangable we can not alter them after creation.

tuple1 = (1,2,3,4,3,4,5,56,6,45)
print(tuple1)

tuple2 = ("rhythm","apple","banana","krishna","mango","orange")
print(tuple2)

tuple3 = ('red','green','blue','yellow')
print(tuple3)

print(type(tuple1))
print(type(tuple2))
print(type(tuple3))

tup = (1)
print(type(tup))  # This will print <class 'int'> because it is not a tuple.
tup = (1,)  # Adding a comma makes it a tuple
print(type(tup))  # This will print <class 'tuple'> because it is now a tuple.
print(tup)

# same as list each element of tuple has it own unique index.This index can be used to 
# access any particular itemsfrom th tuple.

# POSITIVE INDEXING
# as we have seen in list we can access the items of tuple using positive indexing.


print(tuple1[1])
print(tuple1[2])
print(tuple1[3])
print(tuple1[4])

# NEGATIVE INDEXING
# SIMILar to poositive indexing,negative indexingis also used to access items,
# but from th eend of the tuple.the last item has index[-1],
# the second last item has index[-2] and so on.

print(tuple2[-1])
print(tuple2[-2])
print(tuple2[-3])
print(tuple2[-4])
print(tuple2[-4])
print(tuple2[-6])

country = ("India","USA","UK","Nepal","China","Japan")
print(country[-1])
print(country[-2])
print(country[-4])
print(len(country))

if "rhythm" in tuple2:
    print("rhythm is present in tuple2")
else:
    print("rhythm is not present in tuple2")

if "USA" in country:
    print("i am using to avoid someone who does not deserve me")
else:
    print("USA is not present in country tuple")

tuple2 = tuple2 + ("grape", "kiwi")  # Concatenating tuples
print(tuple2)

# SLICING
# Slicing is used to access a range of items in a tuple.
print(tuple1[2:5])  # Accessing items from index 2 to 4
print(tuple2[1:4])  # Accessing items from index 1 to 3
print(tuple3[0:3])  # Accessing items from index 0 to 2

# Slicing with negative indexing
print(tuple1[-5:-2])  # Accessing items from index -5 to -3
print(tuple2[-4:-1])  # Accessing items from index -4 to -2
print(tuple3[-3:-1])  # Accessing items from index -3 to -2

# Slicing with step
print(tuple1[::2])  # Accessing every second item
print(tuple2[1::2])  # Accessing every second item starting from index 1
print(tuple3[::2])  # Accessing every second item in tuple3

# Slicing with negative step
print(tuple1[::-1])  # Reversing the tuple
print(tuple2[::-1])  # Reversing tuple2
print(tuple3[::-1])  # Reversing tuple3

# Converting a tuple to a list
list_from_tuple = list(tuple1)
print(list_from_tuple)  # Converting tuple1 to a list

# Converting a list to a tuple
list_to_tuple = tuple(list_from_tuple)
print(list_to_tuple)  # Converting the list back to a tuple


print(tuple2.count("banana"))
print("Count of 'banana' in tuple2:", tuple2.count("banana"))

print(tuple3.index("green"))  # Count occurrences of "banana"

# In tuple there is no method to append,remove,sort,like list 