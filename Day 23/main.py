import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
cars = CarManager()
score = Scoreboard()
player_timmy = Player()
screen.listen()
screen.onkeypress(player_timmy.up, "Up")
game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    cars.create_car()
    cars.cars_move()
    if player_timmy.is_at_finish_line():
        player_timmy.go_to_start()
        score.increase_score()
        cars.level_up()
    for car in cars.all_cars:
        if car.distance(player_timmy) < 30:
            game_is_on = False
            score.game_over()
screen.exitonclick()
