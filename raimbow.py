import turtle
import colorsys
import time

# Set up screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Rainbow 🌈 by Rhythm")

# Turtle setup
pen = turtle.Turtle()
pen.width(10)
pen.speed(0)

# Colors using HSV for smooth transition
hue = 0
n = 36  # Number of colors/segments in rainbow

for i in range(n):
    # Convert HSV to RGB
    r, g, b = colorsys.hsv_to_rgb(hue, 1, 1)
    pen.pencolor(r, g, b)
    pen.penup()
    pen.goto(0, -10 * i)
    pen.pendown()
    pen.circle(10 * i)
    hue += 1 / n
    time.sleep(0.05)  # little animation delay

pen.hideturtle()
turtle.done()