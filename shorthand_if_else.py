# There is also a short hand if else statement that can be used when the condition being tested in simple
# and the code blocks are executed are short.

# The shorthand if else syntax can be convenient way to write simple if else statements,especially when you want to assign the value of variable based on 
# a condition. However it is not suitable for complex situations where you need to execute multiple statements or perform ore complex logic.In those case it is good to 
# use full if else syntax.

# SYNTAX OF SHORTHAND IF ELSE:
# result = value_if_true if condition else Value_if_false

# if condition:
#     value_if_true
# else:
#     Value_if_false


#1
a = 900
b = 400
print("R") if a < b else print("=") if a == b else print("b")


#2
r = 67
s = 67
print("rhythm") if r >= s else print("no") if r == s else print("Raj")


#3Even or odd
num = 9
result = "even" if num % 2 == 0 else "odd"
print(result)


#4Positive/Negative/Zero
number = -4
result = "Positive" if number > 0 else "zero" if number == 0 else 'negative'
print(result)


#5 Adult or Minor
age = 17
status = "Adult"if age > 18 else "Minor"
print(status)


#6 Pass or Fail
marks = 43
result =  "pass" if marks > 37 else "Fail"
print(result)


#7 Greater number
a,b = 13,18
greater = a if a > b else b
print(greater)


#Discount applied
price = 500
final_price = price - (price*0.2) if price >400 else price
print(final_price)


# Shortest name
name ="Raj"
name1 = "Rhythm"
shortest = name if len(name) < len(name1) else name1
print(shortest)


# Temperature  Check
temp = 35
weather = "Hot" if temp > 30 else "Cool"
print(weather)  # Hot


# Leap year or not
year = 2025
result = "Leap Year" if year % 4 == 0 else "Not Leap Year"
print(result)  # Leap Year
