from turtle import Screen,Turtle
import random
import turtle as t
t.colormode(255)
tim =t.Turtle()
def random_color():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    color = (r,g,b)
    return color

walking = Turtle()
directions = [0,90,180,270]
walking.pensize(10)
walking.speed("fastest")
for _ in range(300):
    walking.color(random_color())
    walking.setheading(random.choice(directions))
    walking.forward(30)








screen = Screen()
screen.exitonclick()
