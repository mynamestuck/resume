from turtle import *

speed(0)

def draw(N, side):
    for i in range(N):
        forward(side)
        angle = 360 / N
        left(angle)

def draw_shapes(side, angle):
    draw(8, side)
    left(angle)
    draw(10, side / 2)
    left(angle)
    draw(12, side / 4)

def mandala(angle, side, repeats, growth=5):
    colors = ["red", "blue", "green", "lightblue", "cyan"]
    for i in range(repeats):
        j = i % len(colors)  # wrap around through the color list
        color(colors[j])
        # increase side length as the mandala progresses
        current_side = side + i * growth
        draw_shapes(current_side, angle)

mandala(30, 100, 50)

done()
