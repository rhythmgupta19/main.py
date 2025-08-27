# dictionary :- dictionaries are ordered collection of data items.They store multiplr items.They  store  multiple items in  singke variable.
# dcitionary items are key value pairs that are separated by commas and enclosed in curly braces.

dict = {
    "rhythm": "a strong,regular,repeated pattern of movement or sound",
    "symphony": "an eloborate musicial component for full archestra",
    "class":"a set of abjects that have common properties",
    "object":"an instance of a class",
    "method":"a function that is defined inside a class",
    "inheritance":"the mechanism of basing an object or class upon another object or class",
    "encapsulation":"the bundling of data with the methods that operate on that data",
    "polymorphism":"the ability to present the same interface for different data types",


}
print(dict["rhythm"])
print(dict["symphony"])
print(dict["class"])
print(dict["object"])
print(dict["method"])
print(dict["inheritance"])
print(dict["encapsulation"])
print(dict["polymorphism"])


info = {"name":"rhythm","age":18,"eligibility":True}
print(info)


dict1 = {
    1:"rhythm is a persom whose ego is moddest",
    2:"rhythm is a person who respects others time ",
    3:"rhythm is a person who is always ready to help others",
    4:"rhythm is a person who is always ready to learn new things", 
    5:"rhythm is a person who is always ready to share his knowledge with others"
}
print(dict1[1])
print(dict1[2])
print(dict1[3])
print(dict1[4])
print(dict1[5])


# ACCESSING SINGLE VALUES:
# Values in dictionary can be accessed ny using keys,We can access dictionary values by mentioning keys either in square brackets or by using get method.

info1 = {"name":"raj","age":19,"gender": "male","hobby":"cocking","city":"Bhopal"
}
print(info1["age"])
print(info1["gender"])
print(info1["name"])
print(info1["hobby"])
# Using get method to access values
#these both print methods give same output.
print(info1.get("name"))
print(info1.get("hobby"))
print(info1.get("city"))
print(info1.get("age"))
print(info1.get("gender"))

        #  OR

# print(info1["name2"])  # This will raise a KeyError if "name2" does not exist
print(info1.get("name2"))  # This will return None if "name2
print(info1.get("name2", "Key not found"))  # This will return "Key not found" if "name2" does not exist


# ACCESSING MULTIPLE VALUES:
# We can print all the values inthe dictionary using values() method

print(info1.keys())
print(info.keys())
print(dict.keys())
print(dict1.keys())


# if we use values inplace of keys we get all the values inside the dictionary 
print(info.values())
print(info1.values())
print(dict.values())
print(dict1.values())


#   accessing key value pairs:
# if we use items inplace of keys we get all the key value pairs inside the dictionary
# We can  print all th evalues pairs inthe dictionary using items() method. method
print(info.items())
print(info1.items())
print(dict.items())
print(dict1.items())

# Iterating through dictionary
# We can iterate through the dictionary using a for loop to access each key-value pair.
print("Iterating through info dictionary:")

for keys in info.keys():
    print(info[keys])

for keys in info1.keys():
    print(info1[keys])

for keys in dict.keys():
    print(dict[keys])

for keys in dict1.keys():
    print(dict1[keys])

# We can also iterate through the values in the dictionary using the values() method.
print("Iterating through values in info dictionary:")

for values in info.values():
    print(values)

for values in info1.values():
    print(values)

for values in dict.values():
    print(values)

for values in  dict1.values():
    print(values)

for key in info.keys():
    print(f" the valueof corresponding to the key {key} is {info[key]}")

for key in info1.keys():
    print(f"the valuue of corresponding to the key {key} is {info1[key]}")

for values in dict.keys():
    print(f"the value of corresponding to the key {values} is {dict[values]}")

for values in dict1.keys():
    print(f"the value of corresponding to the key {values} is {dict1[values]}")

for key,values in info.items():
    print(f"the value of corresponding to the key {key} is {values}")

for key,values in info1.items():
    print(f"the value of corresponding to the key {key} is {values}")

for key,values in dict.items():
    print(f"the value of corresponding to the key {key} is {values}")

for key,values in dict1.items():
    print(f"the value of corresponding to the key {key} is {values}")