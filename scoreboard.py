from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.create_scoreboard()

    def create_scoreboard(self):
        self.hideturtle()
        self.color("white")
        self.penup()
        self.goto(0, 250)
        self.update_scoreboard()

    def update_scoreboard(self):
        text = f"Score: {self.score}"
        font_score = ('Arial', 20, 'normal')

        self.clear()
        self.write(text, align='center', font=font_score)

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()
