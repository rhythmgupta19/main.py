# 🧠 When do you use f?
# You use f when you want to inject a variable or expression into a string.
# The f stands for f-string,
#  short for formatted string literal.
#  You slap an f in front of a string and suddenly {} inside the string can hold live Python expressions.


name = "rhythm"
print(f"hello,{name}!")


a = 4
b= 12
print(f"{a} + {b} = {a+b}")


pi = 3.14159
print(f"pi rounded to 2 decimal:{pi:2f}")


score = 85
print(f"{'passed' if score >= 65 else 'failed'}the test.")


x = 5
y = 9
print(f"{x} times {y} is {x * y}")
# 5 times 3 is 15 


price = 1234.56789
print(f"price: ${price:.2f}")
#  price: $1234.57
print(f"formated:{price:,.2f}")
# formated:1,234.57


from datetime import datetime
now = datetime.now()
print(f"Time: {now:%I:%M %p}")              # Time: 04:30 PM
print(f"Date: {now:%Y-%m-%d (%A)}")         # Date: 2025-05-23 (Friday)


def get_weather():
    return "sunny"
print(f"the weather today is {get_weather()}.")


name = "rhythm"
print(f"your name is lowercase:{name.lower()}")
print(f"your name is shout made:{name.upper()}")


age = 17
print(f"You're {'an adult' if age >= 18 else 'a minor'}")
# boolean logic inline


value = 42
print(f"{value=}")  # value=42








