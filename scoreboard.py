from turtle import Turtle
ALIGNMENT = 'center'
FONT = ("Courier", 36, "bold")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.score=1
        self.color("black")
        self.penup()
        self.goto(0, 240)
        self.write(f"Level: {self.score}", align=ALIGNMENT, font=FONT)


    def update_score(self):
        self.clear()
        self.goto(0, 240)
        self.write(f"Level: {self.score}", align=ALIGNMENT, font=FONT)


    def increase_score(self):
        self.score += 1
        self.update_score()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align=ALIGNMENT, font=FONT)


