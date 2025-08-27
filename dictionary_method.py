# # Dictionary methods
# # dictionary uses several built in method for manipulation.They are listed below

# # 1. Update() Method

dict = {"Rhythm":"boy","Shreya":"girl","laptop":"nonliving","age":18,}
# dict1= {"city":"Rewa","Country":"India","language":"english"}
# dict.update(dict1)  # Merging dict1 into dict
# print("After updating dict with dict1:")
# print(dict)


dict2 = {"name":"rhythm","nature":"calm","passion":"singing","college":"oriental college of technology","city":"bhopal"}
# dict.update(dict2)  # Merging dict2 into dict
# dict2.update(dict1) # Merging dict1 into dict2
# dict2.update(dict) # Merging dict into dict2
# print("After updating dict with dict2:")
# print(dict)
# print("After updating dict2 with dict1:")
# print(dict2)


# # # 2. Clear() Method
dict3 = {"name":"rhythm","age":18,"eligibility":True}
# # dict3.clear()  # This will remove all items from dict3
# # dict.clear() # This will remove all items from dict
# # dict1.clear() # This will remove all items from dict1
# # dict2.clear() # This will remove all items from dict2
# # print("Before clearing dict3:")
# # print(dict3)    
# # print("After clearing dict3:")
# # print(dict3)  # This will print an empty dictionary
# # print("Before clearing dict:")
# # print(dict) # This will print an empty dictionary
# # print("After clearing dict:")
# # print(dict)  # This will print an empty dictionaryK

# ####To running this pop method i comment clear method

# # 3. POP() Method
# The pop() method removes the key value pair whose key is passed as a parameter.

dict.pop("Rhythm")  # This will remove the key "rhythm" and its value from dict
print("After popping 'rhythm' from dict:")
print(dict)

ep1 = {122:23, 123:24, 124:25, 125:26}
ep1.pop(123)  # This will remove the key 123 and its value from ep1
print(ep1)

dict.pop("city", "Key not found")  # This will return "Key not found" if "city" does not exist
print(dict)


#4.popitem() Method
# The popitem() /method removes and returns the last inserted key-value pair as a tuple.
ep1.popitem()  # This will remove and return the last inserted key-value pair
print(ep1)
dict.popitem()
dict2.popitem()
dict3.popitem()

print(dict)
print(dict3)
print(dict2)


ep2 = {567:67,765:65,763:78,987:56,7622:564}
# print(ep2)
# ep2.popitem()
# ep2.pop(567)
# ep2.pop(765)
# ep2.pop(763)
# ep2.pop(987)
# ep2.pop(7622)
# print(ep2)


# DEL() METHOD
# we can also use del keyword to delete the dictionary items.

del ep2[567]
print(ep2)

del ep2[765]
del ep1[122]
print(ep2)
print(ep1)
del dict["Rhtyhm"]
print(dict)