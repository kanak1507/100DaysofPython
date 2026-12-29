from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.penup()
        self.color("white")
        self.goto(0, 270)
        self.hideturtle()
        self.game_score()

    def game_score(self):
        self.write(f"Score = {self.score}", align="center", font=("Courier", 20, "normal"))

    def game_over(self):
        self.penup()
        self.goto(0, 0)
        self.write(f"Game Over!", align="center", font=("Courier", 20, "normal"))
    def increase_score(self):
        self.score += 1
        self.clear()
        self.game_score()

