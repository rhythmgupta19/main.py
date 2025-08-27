# import pyjokes
# print("😂 Python Joke Generator 😂\n")
# while True:
#     print(pyjokes.get_joke())
#     input("Press Enter for another joke (or Ctrl+C to exit)\n")

import turtle
import random

screen = turtle.Screen()
screen.bgcolor("black")
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")

colors = ["red", "orange", "yellow", "green", "blue", "purple"]

for _ in range(10):
    pen.penup()
    pen.goto(random.randint(-300, 300), random.randint(-300, 300))
    pen.pendown()
    for _ in range(36):
        pen.color(random.choice(colors))
        pen.forward(100)
        pen.backward(100)
        pen.right(10)

pen.hideturtle()
turtle.done()
