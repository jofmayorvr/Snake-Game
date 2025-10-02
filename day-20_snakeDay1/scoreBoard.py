import turtle as t
import random
import time

ALIGN = "center"
FONT = ('Arial', 20, 'bold')


class scoreboard(t.Turtle):

    def __init__(self, score):
        super().__init__()
        self.score = score
        self.penup()
        self.color("white")
        self.goto(0, 270)
        self.write(f'Score: {self.score}', align=ALIGN, font=FONT)
        self.hideturtle()

    def refresh(self, score):
        self.clear()
        self.score = score
        self.penup()
        self.color("white")
        self.goto(0, 270)
        self.write(f'Score: {self.score}', align=ALIGN, font=FONT)
        self.hideturtle()


class GameOver(t.Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.write("GAMEOVER", align=ALIGN, font=FONT)
        self.hideturtle()
