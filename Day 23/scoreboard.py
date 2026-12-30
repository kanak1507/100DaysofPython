from turtle import Turtle
FONT = ("Courier", 24, "normal")

#levels
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.penup()
        self.hideturtle()
        self.goto(-275, 265)
        self.write(f"Score: {self.score}", font=FONT, align = "left")

    def increase_score(self):
        self.clear()
        self.score += 1
        self.write(f"Score: {self.score}", font=FONT)
    def game_over(self):
        self.clear()
        self.goto(0,0)
        self.write(f"Game Over!", font=FONT, align = "center")
        self.goto(0,30)
        self.write(f"Score: {self.score}", font=FONT, align = "center")