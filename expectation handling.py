                             #EXCEPTION HANDLING
# Exception handling is the process of responding to unwanted or unexpected events when a computer program runs.
# Exception handling deals with these to avoid the program crashing.
# Exception handling would disrupt the normal flow of a program when an error occurs.
# It allows the program to continue running or to gracefully terminate.
# In Python, exceptions are handled using the try and except blocks.



a= input("enter the number:")
print(f"multiplication table of {a} is: ")
for i in range(1,11):
    print(f"{int(a)} * {i} = {int(a)*i}")

print("this code will rin without showing any error")


a= input("enter the number:")
print(f"multiplication table of {a} is: ")
try:
    for i in range(1,11):
        print(f"{int(a)} * {i} = {int(a)*i}")
except:
    print("invalid input, please enter a valid number")
     
print("this code will run without crashing even if an error occurs")
print("this is the end of the code")
print("thank you for using this code")
print("have a nice day!")


# exception handling test
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Caught ZeroDivisionError: You can't divide by zero.")


#Invalid type conversion test
try:
    value = int("not a number")
except ValueError:
    print("caught value error: invalid conversion")


# Accessing non-existence index error
try:
    number = [1,2,3,4]
    print(number[7])
except IndexError:
    print("value error:index not found in  the list")


# Key not found in the dictionary
try:
    data = {"name": "rhythm","age":18}
    print(data["address"])
except KeyError:
    print("key error:key not found in the dictionary")


#File not find
try:
    f = open("non existent file,txt")
except FileNotFoundError:
    print("file not found error: the file you are trying to open does not exist")
        

# TypeError example
try:
    total = "5" + 10
except TypeError:
    print("You can't add a string and a number.")


# Multiple exceptions handling
try:
    num = int("abc")
    result = 10 / 0
except ValueError:
    print("Conversion failed.")
except ZeroDivisionError:
    print("Zero division occurred.")


# Catching all exceptions
try:
    something_weird = undefined_variable + 5
except Exception as e:
    print("Caught an error:", e)


# invalid integer input 
try:
    age = int(input("enter your age"))
    print(f"you are {age} year old.")
except ValueError as e:
    print("pls enter the valid integer value:", e)


#Key not found in dictionary
try:
    dict = {"name":"Rhythm","age":18,"city":"Bhopal","passion":"singing"}
    print(dict["country"])
except KeyError as e:
    print("enter key is not valid:",e)


# Finally Block Usage
try:
    print("opening file.txt")
    file = open("opening file breathing-mandal.html")
    print(file.read())
except FileNotFoundError as e:
    print("file not found to open")
finally:
    print("This block always executes, whether an exception occurred or not.")


# Raising your own errors
try:
    marks = int(input("enter your number"))
    if marks< 10 or marks >100:
        raise ValueError("marks must between in 10 or 100")
    print(f"marks recorded:",marks)
except ValueError as e:
    print("invalid input:",e)
finally:
    print("Thank you for using the program. Please try again with valid input.")


#Age restriction example
try:
    age = int(input("enter your age to access the content"))
    if age < 18:
        raise PermissionError("You must be at least 18 years old to access this content.")
        # print("you are not able to access this content")  # This line is unreachable after raise
    else:
        print("you can access the content")
except PermissionError as e:
    print("Permission error:", e)
finally:
    print("Thank you for using the program. Please try again with valid input.")  


# Custom Exception Example
class LowBatteryError(Exception):
    pass

try:
    battery = 5  # percentage
    if battery < 10:
        raise LowBatteryError("Battery critically low! Please charge.")
except LowBatteryError as e:
    print("Warning:", e)

