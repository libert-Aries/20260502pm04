import turtle


class Ball:
    def __init__(self):
        self.ball = turtle.Turtle()
        self.ball.speed(0)
        self.ball.shape("square")
        self.ball.color("white")
        self.ball.penup()
        self.ball.goto(0, -200)
        self.base_speed = 3
        self.ball.dx = self.base_speed
        self.ball.dy = self.base_speed

    def move(self):
        self.ball.setx(self.ball.xcor() + self.ball.dx)
        self.ball.sety(self.ball.ycor() + self.ball.dy)

    def check_wall_collision(self, width, height):
        if self.ball.xcor() > (width / 2 - 10):
            self.ball.setx(width / 2 - 10)
            self.ball.dx *= -1

        if self.ball.xcor() < -(width / 2 - 10):
            self.ball.setx(-(width / 2 - 10))
            self.ball.dx *= -1

        if self.ball.ycor() > (height / 2 - 10):
            self.ball.sety(height / 2 - 10)
            self.ball.dy *= -1

    def check_paddle_collision(self, paddle):
        if (self.ball.ycor() > -240 and self.ball.ycor() < -220) and \
           (self.ball.xcor() > paddle.xcor() - 50 and self.ball.xcor() < paddle.xcor() + 50):
            self.ball.sety(-220)
            self.ball.dy *= -1

    def check_brick_collision(self, bricks, game):
        for brick in bricks:
            if brick.is_visible():
                if (self.ball.ycor() > brick.ycor() - 10 and self.ball.ycor() < brick.ycor() + 10) and \
                   (self.ball.xcor() > brick.xcor() - 40 and self.ball.xcor() < brick.xcor() + 40):
                    self.ball.dy *= -1
                    brick.hide()
                    game.update_score(10)
                    return True
        return False

    def reset(self):
        self.ball.goto(0, -200)
        self.ball.dx = self.base_speed
        self.ball.dy = self.base_speed

    def set_speed_multiplier(self, multiplier):
        speed = self.base_speed * multiplier
        if self.ball.dx > 0:
            self.ball.dx = speed
        else:
            self.ball.dx = -speed
        if self.ball.dy > 0:
            self.ball.dy = speed
        else:
            self.ball.dy = -speed

    def xcor(self):
        return self.ball.xcor()

    def ycor(self):
        return self.ball.ycor()
