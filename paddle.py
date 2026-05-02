import turtle


class Paddle:
    def __init__(self):
        self.paddle = turtle.Turtle()
        self.paddle.speed(0)
        self.paddle.shape("square")
        self.paddle.color("white")
        self.paddle.shapesize(stretch_wid=1, stretch_len=6)
        self.paddle.penup()
        self.paddle.goto(0, -250)
        self.move_speed = 20

    def move_left(self, width):
        x = self.paddle.xcor()
        x -= self.move_speed
        if x < -(width / 2 - 60):
            x = -(width / 2 - 60)
        self.paddle.setx(x)

    def move_right(self, width):
        x = self.paddle.xcor()
        x += self.move_speed
        if x > (width / 2 - 60):
            x = (width / 2 - 60)
        self.paddle.setx(x)

    def xcor(self):
        return self.paddle.xcor()

    def ycor(self):
        return self.paddle.ycor()
