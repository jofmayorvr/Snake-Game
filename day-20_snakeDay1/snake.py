import turtle
from turtle import *
import time
import random
from scoreBoard import GameOver

segments = []
STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
up = 90
down = 270
left = 180
right = 0
score = 0
foods = ["foodie"]


class Snake():
    def __init__(self):
        self.segments = []
        self.create()
        self.head = self.segments[0]
        self.validations = True

    def create(self):
        for position in STARTING_POSITIONS:
            self.add_segment(position)

    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.penup()
        new_segment.color("white")
        new_segment.setpos(position)
        self.segments.append(new_segment)

    def extend(self):
        # add a new segment to a snake
        self.add_segment(self.segments[-1].position())

    def move(self):
        for seg_num in range(len(self.segments) - 1, 0,
                             -1):  # BURDA ASLINDA YAPTIĞIMIZ ŞEY ÇOK BASİT SEGMENT OLARAK OLUŞTURDUĞUMUZ LİSTENİN
            # TAM TERSİNE GÖRE ALIP BİRBİRLERİNE LİNKLEMEK
            newX = self.segments[seg_num - 1].xcor()
            newY = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(newX, newY)
        self.head.forward(MOVE_DISTANCE)

    def left(self):
        if self.head.heading() == right:
            pass
        else:
            self.head.setheading(left)

    def right(self):
        if self.head.heading() == left:
            pass
        else:
            self.head.setheading(right)

    def up(self):
        if self.head.heading() == down:
            pass
        else:
            self.head.setheading(up)

    def down(self):
        if self.head.heading() == up:
            pass
        else:
            self.head.setheading(down)

    def validate(self):
        if self.head.xcor() >= 300 or self.head.xcor() <= -300:
            self.validations = False
            gameover = GameOver()

        if self.head.ycor() >= 300 or self.head.ycor() <= -300:
            self.validations = False
            gameover = GameOver()


class food():

    def __init__(self):
        self.isFoodEaten = False
        self.foods = Turtle()
        self.foods.penup()
        self.foods.shape("circle")
        self.foods.color("red")
        self.foods.turtlesize(0.5, 0.5)

    def RandomFood(self):
        self.foods.goto(random.randint(-280, 280), random.randint(-280, 280))

    def Collisondetector(self, head):
        if head.distance(self.foods.pos()) < 20:
            self.isFoodEaten = True
            time.sleep(0.001)

            self.foods.goto(random.randint(-300, 300), random.randint(-300, 300))

    isFoodEaten = False
