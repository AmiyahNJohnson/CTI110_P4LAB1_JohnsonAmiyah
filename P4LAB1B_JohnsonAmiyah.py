# CTI-110
# P4LAB1B_JohnsonAmiyah
# Draw initials using turtle graphics
# Date: 10/29/2025
# Author: Amiyah Johnson

import turtle

# Set up turtle
t = turtle.Turtle()
t.pensize(5)
t.color("green")

# Draw first initial: A
t.left(75)
t.forward(100)
t.right(150)
t.forward(100)
t.backward(50)
t.right(105)
t.forward(35)

# Move to draw second initial: J
t.penup()
t.goto(150, 0)
t.pendown()
t.color("purple")

t.forward(50)
t.backward(100)
t.circle(50, 180)

# End the drawing
turtle.done()
