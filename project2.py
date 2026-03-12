'''
Samuel Tuck
A simple scene of a house with a fence, trees, clouds, and the sun.
'''
# I did copy and paste the starter code, but I wrote all the functions and the scene myself (with help from AI on some aspects).
# loads the Turtle graphics module, which is a built-in library in Python
import turtle
import math

def setup_turtle():
    """Initialize turtle with standard settings"""
    t = turtle.Turtle()
    t.speed(0)  # Fastest speed
    screen = turtle.Screen()
    screen.title("Turtle Graphics Assignment")
    return t, screen


def draw_rectangle(t, width, height, fill_color=None):
    """Draw a rectangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_square(t, size, fill_color=None):
    """Draw a square with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    if fill_color:
        t.end_fill()


def draw_triangle(t, size, fill_color=None):
    """Draw an equilateral triangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    if fill_color:
        t.end_fill()


def draw_circle(t, radius, fill_color=None):
    """Draw a circle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    t.circle(radius)
    if fill_color:
        t.end_fill()


def draw_polygon(t, sides, size, fill_color=None):
    """Draw a regular polygon with given number of sides"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.right(angle)
    if fill_color:
        t.end_fill()

def draw_curve(t, length, curve_factor, segments=10, fill_color=None):
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
        
    segment_length = length / segments
    original_heading = t.heading()
    
    for i in range(segments):
        angle = curve_factor * math.sin(math.pi * i / segments)
        t.right(angle)
        t.forward(segment_length)
        t.left(angle)
    
    t.setheading(original_heading)
    
    if fill_color:
        t.end_fill()

def draw_tree(t, x, y,):
    jump_to(t, x, y + 60)
    draw_rectangle(t, 20, 60, "brown")  # Tree trunk
    jump_to(t, x - 30, y + 60)
    draw_triangle(t, 80, "green")  # Leaves

def draw_fence(t):
    """Draw a simple fence along the front of the house, skipping the door"""
    fence_y = -70  # ground level
    post_width = 10
    post_height = 40

    # manually places posts along x-axis
    for x in range(-100, 101, 10):  # from left edge to right edge of house
        # Skip the door area (-20 to 20)
        if -30 <= x <= 20:
            continue
        jump_to(t, x, fence_y)
        draw_rectangle(t, post_width, post_height, "saddlebrown")

def draw_cloud(t, x, y):
    """Draw a simple cloud using overlapping circles"""
    jump_to(t, x, y)
    draw_circle(t, 20, "white")
    jump_to(t, x + 15, y + 10)
    draw_circle(t, 20, "white")
    jump_to(t, x + 30, y)
    draw_circle(t, 20, "white")
    jump_to(t, x + 15, y - 10)
    draw_circle(t, 20, "white")

def jump_to(t, x, y):
    """Move turtle without drawing"""
    t.penup()
    t.goto(x, y)
    t.pendown()


def draw_scene(t):
    
    screen = t.getscreen()
    screen.bgcolor("skyblue")

    # Ground
    jump_to(t, -600, -100)
    draw_rectangle(t, 1200, 1200, "green")

    # House body
    jump_to(t, -75, 50)
    draw_square(t, 150, "tan")

    # Roof
    jump_to(t, -90, 50)
    draw_triangle(t, 180, "brown")

    # Window
    jump_to(t, 0, 0)
    draw_circle(t, 20, "lightblue") 
    jump_to(t, -20, 20)  # Left side of circle
    t.pendown()
    t.goto(20, 20)       #Right side of circle
    t.penup()
    jump_to(t, 0, 0)    # start bottom of circle
    t.pendown()
    t.goto(0, 40)        # go to top of circle
    t.penup()

    # Door
    jump_to(t, -20, -30)
    draw_rectangle(t, 40, 70, "darkred")

    # Sun
    jump_to(t, 250, 250)
    draw_circle(t, 40, "yellow")

    #Draw trees 
    jump_to(t, -150, -100)
    draw_tree(t, -250, -100)
    jump_to(t, 10, -100)
    draw_tree(t, 250, -100)
    jump_to(t, 110, -100)
    draw_tree(t, -300, -100)
    jump_to(t, 10, -100)
    draw_tree(t, 300, -100)
    jump_to(t, -150, -100)
    draw_tree(t, -350, -100)
    jump_to(t, 10, -100)
    draw_tree(t, 350, -100)
    jump_to(t, 110, -100)
    draw_tree(t, -400, -100)
    jump_to(t, 10, -100)
    draw_tree(t, 400, -100)
    
    # Fence
    draw_fence(t)

    # Clouds
    draw_cloud(t, -200, 200)
    draw_cloud(t, -300, 300)
    draw_cloud(t, -400, 150)
    draw_cloud(t, 100, 180)
    draw_cloud(t, 300, 220)

def main():
    t, screen = setup_turtle()
    draw_scene(t)
    screen.mainloop()


if __name__ == "__main__":
    main()
