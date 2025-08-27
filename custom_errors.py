# # In python,we can also raise an error by using the "raise" keyword 
# # In python, we can defined custom exception by creating a new class that is derived from builtin exception class 


# a = int(input("enter the value btw 5 and 9"))
# if(a<5 or a>9):
#     raise ValueError ("value should be in btw 5 and 9")



# salary= int(input("enter the amount of salary"))
# if not 20000 < salary < 50000:
#     raise ValueError ("not a valid salary")


# people = int (input("enter the number of people"))
# if not 100< people <200:
#     raise ValueError("enter the correct value")
# else:
#     print("thanks for using program")


# #This raise the error 
# people = int (input("enter the number of people"))
# if 100< people <200:
#     raise ValueError("enter the correct value")
# else:
#     print("thanks for using program")


# city = input("enter the name of city")
# if city == "London":
#     raise ValueError ("enter the right name of city")
# else:
#     city = input("enter another name")
#     if city == "Bhopal":
#         print("you are done")
# print("you successfully run this code")


# # index error
# def get_item(lst, index):
#     if index >= len(lst):
#         raise IndexError("index out of range")     #It generate IndexError if value of index is more than length of of list
#     return(lst[index])
# print(get_item([1,2,3], 8))
# print(get_item([1,2,3,4,5], 7))


# #Key Error
# def get_value(d ,key):
#     if key not in d:
#         raise KeyError (f"key '{key}' not found in dictionary!")     #It raise error if value is not match with dictionary
#     return d[key]
# print(get_value({"name":"Rhythm","age":18},"name"))
# print(get_value({"name":"Rhythm","age": 19},"Address"))



# # Assertion Error 
# def check_positive(num):
#     if num <= 0:
#         raise AssertionError("number must be positive")    # If value is negative it raise an error
#     return num
# print(check_positive(7))
# print(check_positive(-2))


# #File not found error
# def open_file(filename):
#     if filename != "data.txt":
#         raise FileNotFoundError(f"file '{filename}' not found!")
#     return "File opened successfully"
# print(open_file("data.txt"))
# print(open_file("data.txt"))
# print(open_file("notes.txt"))


# # Over Flow Error 
# def multiply_big_numbers (a , b):
#     result = a*b
#     if result > 1e308: #simulating overflow
#         raise OverFlowError ("number to large to handle!")
#     return result
# print(multiply_big_numbers(10 , 20))
# print(multiply_big_numbers(2000**34 , 3440**87))
# print(multiply_big_numbers(987654321, 123456789))




#Stop Iteration
def manual_iterator(limit):
    for i in range (limit):
        yield i
    raiseStopIteration("no more item to iterate!")
it = manual_iterator(3)
print(next(it))
print(next(it))
print(next(it))
print(next(it))    # Raises Stop iteration