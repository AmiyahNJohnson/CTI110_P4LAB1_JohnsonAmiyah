# CTI-110
# P4LAB1A_JohnsonAmiyah
# Draw a square and a triangle using turtle graphics
# Date: 10/29/2025
# Author: Amiyah Johnson

import turtle

# Set up turtle
t = turtle.Turtle()
t.pensize(3)
t.color("blue")

# Draw a square using a for loop
for side in range(4):
t.forward(100)
t.right(90)

# Move to a new position before drawing the triangle
t.penup()
t.goto(-50, -50)
t.pendown()
t.color("red")

# Draw a triangle using a while loop
count = 0
while count < 3:
t.forward(100)
t.left(120)
count += 1

# End the drawing
turtle.done()
