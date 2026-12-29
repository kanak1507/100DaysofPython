from turtle import Screen
from snake import Snake
import time
from food import Food
from score import Score
screen = Screen()
screen.setup(width=600,height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)
snake = Snake()
food = Food()
snake_score = Score()
screen.listen()
food.draw()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")
is_game_on = True
while is_game_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    if snake.snake_head.distance(food) < 20:
        food.draw()
        snake.extend()
        snake_score.increase_score()
    if snake.snake_head.xcor() > 270 or snake.snake_head.xcor() < -270 or snake.snake_head.ycor() < -270 or snake.snake_head.ycor() > 270:
        is_game_on = False
        snake_score.game_over()
    for segment in snake.segments[1:]:
        if snake.snake_head.distance(segment) < 10:
            is_game_on = False
            snake_score.game_over()
screen.exitonclick()
