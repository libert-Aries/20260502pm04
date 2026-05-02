import turtle


class Brick:
    def __init__(self, x, y, color):
        self.brick = turtle.Turtle()
        self.brick.speed(0)
        self.brick.shape("square")
        self.brick.color(color)
        self.brick.shapesize(stretch_wid=1, stretch_len=4)
        self.brick.penup()
        self.brick.goto(x, y)
        self._is_visible = True

    def hide(self):
        self.brick.goto(2000, 2000)
        self._is_visible = False

    def reset(self, x, y):
        self.brick.goto(x, y)
        self._is_visible = True

    def is_visible(self):
        return self._is_visible

    def xcor(self):
        return self.brick.xcor()

    def ycor(self):
        return self.brick.ycor()
