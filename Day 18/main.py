from turtle import Turtle, Screen
import random
tim = Turtle()
colors = [
    "red", "crimson", "coral", "orange", "gold",
    "yellow", "lime green", "green", "forest green", "spring green",
    "turquoise", "cyan", "deep sky blue", "dodger blue", "blue",
    "navy", "indigo", "purple", "orchid", "deep pink"
]
tim.pen()
for sides in range(3,11):
    tim.color(random.choice(colors))
    angle = 360/sides
    for side in range(sides):
        tim.forward(90)
        tim.right(angle)
# for _ in range(4):
#     tim.forward(100)
#     tim.left(90)
# for _ in range(5):
#     tim.forward(100)
#     tim.left(72)
# for _ in range(6):
#     tim.forward(100)
#     tim.left(60)
# for _ in range(7):
#     tim.forward(100)
#     tim.left(51.43)
# for _ in range(8):
#     tim.forward(100)
#     tim.left(45)
# for _ in range(9):
#     tim.forward(100)
#     tim.left(40)
# for _ in range(10):
#     tim.forward(100)
#     tim.left(36)
#

screen = Screen()
screen.exitonclick()
