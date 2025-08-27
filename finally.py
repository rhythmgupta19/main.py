# FINALLY CLAUSE
# the finally code is a;soa part of the exception handling ,when we handle exception using the try and except block ,we can include a finally Block at the end 
# The finally block is always executed,regardless whether code is executed or not. 

#Basic finally example
try:
    l= [1,2,3,4,5,]
    i= int(input("enter the number:"))
    print(l[i])
except:
    print("an error occurred")
finally:
    print("this block always executed")



# Example with file handling
try:
    print("opening file...")
finally:
    print("file closed (cleanup done)")


    #try-except-finally example
try:
    num = 10/0
except ZeroDivisionError:
    print("you can not divide by zero")
finally:
    print("This block always executes,even if an exception occurs")


# try-finally with un handled exception 

try:
    try:
        print("before error")
        x = 1/0
    finally:
        print("cleanup code executed")
except ZeroDivisionError:
    print("ZeroDivisionError caught, but finally block executed first")



# Finally with return statement
def test():
    try:
        return "from try block"
    finally:
        print("finally executed")
print(test())



# finally overriding return 
def test():
    try:
        return"from try block"
    finally:
        return "finally block"
print(test())


# Finally with break statement
for i in range(3):
    try:
        print(i)
        break
    finally:
        print("finally executed")



#Finally with file handling
try:
    file = open("sample.text", "w")
    file.write("hello,world!")
finally:
    file.close()
    print("File closed.")


# Finally with multiple exceptions
try:
    value = int("abc")  # ValueError
except ValueError:
    print("Invalid value!")
finally:
    print("Finally block executed.")



# finally with nested try 
