''''''
# project1.py
# Author: Samuel Tuck
# Date: 2026-01-14
# Description: This script creates a landscape with a house, the sun, and a forrest
''''''
import turtle

#setup the screen
pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.bgcolor("lightblue")

# Function to draw a rectangle
# Used AI to help develop the function, then utilized this format for any other necessary shapes
def draw_rectangle(width, height, color):
    pen.fillcolor(color)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(width)
        pen.left(90)
        pen.forward(height)
        pen.left(90)
    pen.end_fill()

# Function to draw a traiangle 
def draw_triangle(side_length, color):
    pen.fillcolor(color)
    pen.begin_fill()
    for _ in range(3):
        pen.forward(side_length)
        pen.left(120)
    pen.end_fill()
#Draw circle 
def draw_circle(radius, color):
    pen.fillcolor(color)
    pen.begin_fill()
    pen.circle(radius)
    pen.end_fill()

#Draw trees 
def draw_tree(x, y):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    draw_rectangle(20, 60, "brown")  # Tree trunk
    pen.penup()
    pen.goto(x - 30, y + 60)
    pen.pendown()
    draw_triangle(80, "green")  # Leaves

# Ground
pen.penup()
pen.goto(-400,-300)
pen.pendown()
draw_rectangle(800,400,"green") 

# House base
pen.penup()
pen.goto(-300,-100)
pen.pendown()
draw_rectangle(170,170,"red")

# Roof
pen.penup()
pen.goto(-330,70)
pen.pendown()
draw_triangle(230,"brown")

# Door
pen.penup()
pen.goto(-240,-100)
pen.pendown()
draw_rectangle(50,90,"peru")

#Door Knob 
pen.penup()
pen.goto(-195,-60)
pen.pendown()
pen.dot(10,"black")

# Window
pen.penup()
pen.goto(-215,100)
pen.pendown()
draw_circle(30,"lightblue")

# Sun 
pen.penup()
pen.goto(250,200)
pen.pendown()
draw_circle(50,"yellow")

# Drawing trees at random locations
# I definetly don't completely understand how this code works, however the general idea makes sense to me
# and it seems to be the most simplistic way to create a forrest without reprogramming each individual tree.
# Also relied on CHATGPT to help me with this portion of the code
import random
import math

num_trees = 50

for _ in range(50):
    x = random.randint(0,300) 
    y = random.randint(-300, 50) 
    draw_tree(x, y)

turtle.done()