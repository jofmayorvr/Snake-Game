from turtle import *
from snake import *
import time
from scoreBoard import scoreboard

screen = Screen()
screen.setup(width=600, height=600)

screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snake = Snake()

screen.listen()

screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")

score_board = scoreboard(score)

food = food()
food.RandomFood()

while snake.validations == True:
    screen.update()
    time.sleep(0.06)
    snake.move()
    snake.validate()
    food.Collisondetector(snake.head)

    # detect food was eaten
    if food.isFoodEaten == True:
        score += 1
        snake.extend()
        food.isFoodEaten = False
        score_board.refresh(score)

    # detect colision with tail
    for i in snake.segments:
        if i == snake.head:
            pass
        elif snake.head.distance(i) < 10:
            game = GameOver()
            snake.validations = False

if snake.validations == False:
    snake.validate()

screen.exitonclick()
