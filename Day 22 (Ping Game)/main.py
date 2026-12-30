from turtle import Screen
import time
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
screen = Screen()
# 1.Create the game screen
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong Game!")
screen.tracer(0)
score = Scoreboard()
ball = Ball()
right_paddle = Paddle((350,0))
left_paddle = Paddle((-350,0))
screen.listen()
screen.onkeypress(right_paddle.move_up, "Up")
screen.onkeypress(right_paddle.move_down, "Down")
screen.onkeypress(left_paddle.move_up, "w")
screen.onkeypress(left_paddle.move_down, "s")

is_game_on = True
while is_game_on:
    time.sleep(ball.ball_speed)
    screen.update()
    ball.move()
    #Detect collision with the top and bottom walls and bounce
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()
    #Detect collision with the paddles and bounce back
    if ball.distance(right_paddle) < 50 and ball.xcor() > 320 or ball.distance(left_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()
    #Detect when right paddle misses the ball
    if ball.xcor() > 380:
        ball.reset_pos()
        score.l_point()
    #Detect when left paddle misses the ball
    if ball.xcor() < -380:
        ball.reset_pos()
        score.r_point()
    if score.l_score == 5 or score.r_score == 5:
        score.game_over()
        is_game_on = False
screen.exitonclick()
