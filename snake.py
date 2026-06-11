from turtle import Turtle

# Constants
RIGHT = 0
UP = 90
LEFT = 180
DOWN = 270

LIMIT = 290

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
        self.positions = [self.snake[1].pos(), self.snake[2].pos()]

    def create_snake(self):
        for i in range(3):
            snake_segment = create_segment()

            x_pos = snake_segment.xcor() - 20 * i
            snake_segment.setpos(x_pos, snake_segment.ycor())
            self.snake.append(snake_segment)

    def add_segment(self):
        snake_segment = create_segment()
        snake_segment.goto(self.snake[-1].pos())
        self.positions.append(snake_segment.pos())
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
            new_pos = self.snake[i - 1].pos()
            self.snake[i].setpos(new_pos)
            self.positions[i - 1] = new_pos
        self.head.forward(20)

    def game_over(self):
        x_cord = self.head.xcor()
        y_cord = self.head.ycor()

        hit_wall = x_cord < -LIMIT or x_cord > LIMIT or y_cord < -LIMIT or y_cord > LIMIT
        hit_self = self.head.pos() in self.positions

        if hit_wall or hit_self:
            game_over = Turtle()
            game_over.color("white")
            game_over.write("Game Over", align="center", font=("Arial", 20, "normal"))
            return True
        return False
