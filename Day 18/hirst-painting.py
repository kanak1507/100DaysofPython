import turtle as t
import random
tim = t.Turtle()
tim.speed("fastest")
tim.penup()
tim.hideturtle()
t.colormode(255)
num_of_dots = 100
colors = [(57, 94, 153), (18, 27, 56), (29, 45, 136), (118, 153, 185), (20, 30, 25), (142, 172, 152), (32, 29, 21), (79, 118, 190), (169, 180, 119), (81, 105, 92), (170, 164, 45), (204, 210, 121), (98, 101, 64), (27, 21, 26), (94, 140, 153), (106, 142, 124), (192, 213, 195), (172, 204, 178), (72, 81, 30), (210, 217, 185), (48, 74, 59), (187, 207, 223), (37, 74, 83), (162, 185, 229), (92, 84, 90), (168, 201, 208), (225, 202, 22), (83, 54, 49), (75, 56, 63), (158, 151, 156)]
# go to the bottom-left corner, only once
tim.setheading(225)
tim.forward(300)
tim.setheading(0)
num_of_dots = 100
for d_count in range(1, num_of_dots+1 ):
    tim.dot(20, random.choice(colors))
    tim.forward(50)
    if d_count % 10 == 0:    # after every 10th dot, start a new row
        tim.setheading(90)
        tim.forward(50)
        tim.setheading(180)
        tim.forward(500)
        tim.setheading(0)
screen = t.Screen()
screen.exitonclick()
# import colorgram
# color_tup = []
# colors = colorgram.extract('stars.jpg',30)
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r,g,b)
#     color_tup.append(new_color)
# print(color_tup)
'''# Notes: turtle dot painting

**Aim:** draw a 10 × 10 grid of randomly colored dots.

### Modules
A module is a file of ready-made code that you import. It saves you from writing everything yourself.
- `turtle` handles drawing. It is built on Tkinter, Python's standard toolkit for making windows.
- `random` makes choices using *pseudo-random* numbers, which come from a formula but look random.

### Objects and methods
An object is a thing that holds its own data and can do actions. Those actions are called methods. Tim is an object with his own position, direction and pen, and moving forward is one of his methods. This style is called object-oriented programming (OOP).

Using one turtle consistently matters. Calling drawing commands on the module itself creates a second, separate turtle, which caused your original bug.

### RGB colors and tuples
Each color mixes red, green and blue, each from 0 to 255. All zeros gives black, and all 255 gives white. Each color is stored as a tuple, a group of values that can't be changed after it's made. All the tuples sit in a list, which *can* be changed.

### Coordinates and direction
The screen's center is (0, 0). Headings are in degrees: 0 is east, 90 north, 180 west and 270 south. Tim starts at the center and moves 300 steps at 225 degrees, landing at about (-212, -212).

### Loop
A `for` loop repeats a block a set number of times. `range(1, 101)` counts from 1 to 100, leaving out 101. In each round, Tim draws one dot and steps 50 forward.

### Condition and modulo
An `if` statement runs its block only when something is true. The modulo operator gives the remainder, so a remainder of 0 after dividing by 10 means a row is complete. Tim then moves up 50 and back 500.

### Common mistakes
- Mixing up the module and your turtle object.
- Wrong indentation, which puts a line in the wrong block.
- Repeating the starting move inside the loop.
- Forgetting that `range` excludes the end number.'''