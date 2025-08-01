# STRING FORMATTTING IN PYTHON
# string formating in python is done in python ny format method.
# it is also known as literal string interpolation or more commanly as f-string
# String formatting using the format() method
# Using the format() method, you can insert values into a string by using curly braces {} as placeholders.




intro = "My name is {} and I am from {}"
name = "Arjun"
country = "India"
print(intro.format(name, country))
print(intro.format(country, name))


Format = "My name is {1} and I am from {0}"
name = "Rudra"
country = "Pakistan"
print(Format.format(country, name))


price = 76.484
txt = f"For only {price:.2f} dollars!"
print(txt)

name = "Rhythm"
age = 21
print(f"My name is {name} and I am {age} years old.")


price = 49.99
quantity = 3
total_cost = price * quantity
print(f"total cost is {total_cost:.2f}")


a = 10
b = 5
print(f"{a} + {b} = {a + b}")


name = "Rhythm"
print(f"|{name:<10}| left aligned")
print(f"|{name:^10}| center aligned")
print(f"|{name:>10}| right aligned")


def greet(name):
    return f"Hello, {name}!"
print(f"Greeting: {greet('Rhythm')}")


from datetime import datetime
now = datetime.now()
print(f"Current time: {now:%Y-%m-%d %H:%M:%S}")


print(f"{2*30}")
print(type(f"{2*3098766}"))


print(f"i want to use f-string like this:hey my name is {{name}} and i am from {{city}} and i am currently pursuing my {{course}} course")
# This will print the string with curly braces escaped, so they are not treated as placeholders.


name = "rhythm"
age = 18
print(f"my nam is {name} and i am {age} year old")
print("my name {1} and i am {0} year old".format(name,age))
print("my name is {n} and i i am {a} yesr old".format(n = name, a = age))


# CODE FORMAT
# %S = STRING
# %d = INTEGER
# %f = FLOAT

language = "python"
version = 3.10
print("i am learning %s verrsion %f.2f" %(language,version))

pi = 3.1415926535
print(f"pi roundedtwo decimal places:{pi:.2f})")
print(f"pi (with padding):{pi:10.2f}")


score = 89.3887
print(f"score:{score:.1%}")  # this converts the score to a percentage (i.e,multiplies by 100 and adds a % sign)
print(f"score:{score:.1}")

price = 4999.999999
print(f"price: ${price:,.2f}")  # this formats the price with commas as thousands separators and two decimal places")

# | Syntax | Meaning      |
# | ------ | ------------ |
# | `<`    | Left align   |
# | `>`    | Right align  |
# | `^`    | Center align |
# | `:`    | Format spec  |

name = 'rhythm'
print(f"|{name:<10}|")  # Left aligned
print(f"|{name:>10}|")  # Right aligned
print(f"|{name:^10}|")  # Center aligned


id = 429877977
print(f"User ID: {id:098d}")  # This formats the ID with leading zeros to make it 98 digits long


from datetime import datetime
now = datetime.now()
print (f"current time: {now:%y-%m-%d %H:%M:%M}") 
# This formats the current date and time in the specified format (year-month-day hour:minute:second)


x = 198
y = 100
print(f"{x} divided by {y} is {x/y:.2f}")  # This formats the division result to two decimal places


num = 255
print(f"Hex: {num:x}, Binary: {num:b}, Octal: {num:o}")
# This formats the number in hexadecimal, binary, and octal formats


name = "rhythm"
marks = 92.3456
print(f"Student: {name:<10} | Marks: {marks:>6.2f}")







