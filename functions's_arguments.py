# ther are four types of arguments that we can provide in function.
# a-Default arguments
# b-Keyword arguments
# c-variable length arguments
# d-required arguments


# def average(a,b):
#     print("the average is",(a+b)/2)
# average(10,12)


def average(a=23,b=87):
    print("average",(a-b)/2)

average()
average(1,5)
average(5)
average(b=9)
average(a=39838)

def greet(name = "stranger"):
    print(f"hello,{name}!")

greet("rhythm")
greet("shreya")


def name(fname,lname = "Gupta"):
    print("hello,",fname,lname)

name = ("rhythm")

def name(fname,mname = "kumar", lname = "Gupta"):
    print("hello", fname , mname, lname)

name("Rhythm",)
name("rishi","Gupta")

# def make_coffee(type="latte",sugar=1):
#     print(f"here's your{type} with{sugar}spoon(s) of sugar!")

#     make_coffee()
#     make_coffee("espresso",0)
#     make_coffee(sugar = 2)

# this will not give output else not having any error


# KEYWORD ARGUMENTS:
#  Python's way of letting you skip the guessing game and just say what you mean.

def multiply(a,b):
    print("multiply",(a*b)/4)

multiply(b=3838,a=93939)

def introduce(name,age,city):
    print(f"my name is {name},i am {age} year old,and i live in{city}.")
# using keyword arguments
introduce(name="rhythm",age = 18,city = "Bhopal")
introduce(city = "rewa",name="Raj",age = 18)

def book_ticket(name, destination="Goa", seats=1):
    print(f"{name} booked {seats} seat(s) to {destination}.")

book_ticket("Rhythm")
book_ticket(name="shreya", seats=2)
book_ticket(destination="Manali", name="Rudra", seats=3)

# REQUIRED ARGUMENTS:
# Required arguments are the parameters without default values. If you don’t pass them when calling the function, Python throws a tantrum (aka an error).

def divide(a,b=45):
    print(divide,(a/b))

divide(a=45)

def send_mail (to,subject,message):
    print(f"sending the email to {to} with subject '{subject}':{message} ")

send_mail("ridamg636@gmail,com","hey!","dont forgot to study!")
# send_mail("rhythm@example.com", "Hey!") this will throws an error.

def book_flight(name, destination, seats=1):  # name & destination are required
    print(f"{name} booked {seats} seat(s) to {destination}.")

book_flight("Rhythm", "Goa")          # ✅ uses default seats=1
# book_flight("Rhythm") this will shows an error because we dont provide it destination which is required argument.              # ❌ missing 'destination'


# VARIABLE LENGTH ARGUMENTS:
# Use it when you're not sure how many arguments will be passed.

def average(*numbers):
    print(type(numbers))
    sum = 0
    for i in numbers:
        sum = sum +i
    print("average is :",sum /len(numbers))

average(2,3,4,5,5)
average(15,25,35,45,55,65,75,85)

def add_numbers(*args):
    # *args collects all extra positional arguments into a tuple.
    total = sum(args)
    print(f"Sum is: {total}")

add_numbers(1, 2)
add_numbers(5, 10, 15, 20)

def show_profile(**kwargs):
    # **kwargs collects all extra keyword arguments into a dictionary.
    for key, value in kwargs.items():
        print(f"{key}: {value}")

show_profile(name="Rhythm", age=21, city="Mumbai")

# RETURN STATEMENT 
# The return statement is used to return the
# value of the expression back to calling function.
# The return statement ends a function and sends back
#  a value to the caller. It’s how a function gives you something back,

def average(*numbers):
       sum = 0
       for i in numbers:
         sum = sum + i
    #    return 89
       return sum / len(numbers)
    # if we dont write return fun it throws none type 
c = average(45,75,335,246)
print(c)
# in this case calling function is "average"

def add(a, b):
    return a + b

result = add(5, 3)
print(result)  # Output: 8

def greet(name):
    return f"Hello, {name}!"

message = greet("Rhythm")
print(message)  # Output: Hello, Rhythm!

def get_stats(numbers):
    return min(numbers), max(numbers), sum(numbers)

low, high, total = get_stats([4, 8, 2, 10])
print(low, high, total)  # Output: 2 10 24

def bad_add(a, b):
    print(a + b)

x = bad_add(3, 4)
print(x)  # Output: 7 (from inside the function), None (x has no value)
