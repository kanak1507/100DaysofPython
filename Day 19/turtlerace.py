from turtle import Turtle, Screen
import random

is_race_on = False
colors = ["red", "green", "blue", "yellow", "pink", "orange"]

screen = Screen()
screen.setup(width=500, height=400)
bet = screen.textinput("Make your bet!", "Which turtle will win? Enter a color:")
y_pos = [-70, -40, -10, 20, 50, 80]
all_turtles = []

for turtle_index in range(0, 6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y_pos[turtle_index])
    all_turtles.append(new_turtle)

if bet:
    user_bet = bet.lower()
    is_race_on = True

while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winning_color = turtle.pencolor()

            # Create a dedicated turtle to write the result in the center
            writer = Turtle()
            writer.hideturtle()
            writer.penup()
            writer.goto(0, 140)  # Top-center of the screen

            if winning_color == user_bet:
                message = f"You win! The {winning_color} turtle is the winner!"
            else:
                message = f"You lose! The {winning_color} turtle is the winner!"

            print(message)
            writer.write(message, align="center", font=("Arial", 16, "bold"))
            break  # Stops the rest of the turtles from taking one last step

        rand_dist = random.randint(0, 10)
        turtle.forward(rand_dist)

screen.exitonclick()
















