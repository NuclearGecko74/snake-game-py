from turtle import Turtle

# Constants
RIGHT = 0
UP = 90
LEFT = 180
DOWN = 270

def create_segment():
    segment = Turtle(shape="square")
    segment.color("white")
    segment.penup()
    return segment

class Snake:
    def __init__(self):
        self.snake = []
        self.create_snake()
        self.head = self.snake[0]

    def create_snake(self):
        for i in range(3):
            snake_segment = create_segment()

            x_pos = snake_segment.xcor() - 20 * i
            snake_segment.setpos(x_pos, snake_segment.ycor())
            self.snake.append(snake_segment)

    def add_segment(self):
        snake_segment = create_segment()
        self.snake.append(snake_segment)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def move(self):
        for i in range(len(self.snake) - 1, 0, -1):
            self.snake[i].setpos(self.snake[i - 1].pos())
        self.head.forward(20)

