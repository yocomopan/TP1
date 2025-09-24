from turtle import *
import random

colors = ["red", "orange", "yellow", "lime", "green", "blue"]
bgcolor("black")

b = 5
color_index = 0

num_iteration = 500


def reset_all():
    global b
    resetscreen()
    penup()
    home()
    b = 0


def update_turtle():
    global color_index, b
    color_index = color_index + 1
    if color_index == len(colors):
        color_index = 0
    pendown()
    speed(0)
    pen(pensize=6)
    pencolor(colors[color_index])
    forward(b)
    left(65)
    b = b + 5


while True:
    update_turtle()

    if b % num_iteration == 0:  #
        reset_all()

