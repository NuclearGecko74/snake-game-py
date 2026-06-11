import time
from turtle import Screen

from scoreboard import Scoreboard
from snake import Snake
from food import Food

# Set up Window 600x600 pixels
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)

# Instantiate our classes
snake = Snake()
food = Food()
scoreboard = Scoreboard()

# Event listener
screen.listen()
screen.onkey(key="w", fun=snake.up)
screen.onkey(key="s", fun=snake.down)
screen.onkey(key="a", fun=snake.left)
screen.onkey(key="d", fun=snake.right)

# Game Loop
speed = 0.11
while True:
    snake.move()

    screen.update()
    time.sleep(speed)

    # Check collision with food
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.add_segment()
        scoreboard.increase_score()

# Exit on click might never execute lol
screen.exitonclick()
