import turtle
import math

t = turtle.Turtle()
t.speed(10)
turtle.bgcolor("black")
t.color("red")

def petalo():
    for _ in range(2):
        t.forward(100)
        t.right(60)
        t.forward(100)
        t.right(120)

t.penup()
t.goto(0, -50)
t.pendown()
for _ in range(6):
    petalo()
    t.right(60)

t.penup()
t.goto(0, 0)
t.pendown()
t.color("yellow")
t.begin_fill()
t.circle(20)
t.end_fill()

t.hideturtle()
turtle.done()