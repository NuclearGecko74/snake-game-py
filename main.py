import time
from turtle import Screen

from snake import Snake
from food import Food

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)


snake = Snake()
food = Food()

screen.listen()
screen.onkey(key="w", fun=snake.up)
screen.onkey(key="s", fun=snake.down)
screen.onkey(key="a", fun=snake.left)
screen.onkey(key="d", fun=snake.right)

speed = 0.11
while True:
    screen.update()
    time.sleep(speed)

    snake.move()

    if snake.head.distance(food) < 15:
        food.refresh()
        snake.add_segment()

screen.exitonclick()
