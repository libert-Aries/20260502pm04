import turtle
import tkinter as tk
from paddle import Paddle
from ball import Ball
from brick import Brick
from game import Game


WIDTH = 800
HEIGHT = 600
BRICK_ROWS = 5
BRICK_COLS = 8
BRICK_WIDTH = 80
BRICK_HEIGHT = 25
BRICK_START_Y = 200
BRICK_COLORS = ["red", "orange", "yellow", "green", "blue"]
GAME_SPEED = 10


def create_bricks():
    bricks = []
    for row in range(BRICK_ROWS):
        for col in range(BRICK_COLS):
            x = -350 + col * BRICK_WIDTH
            y = BRICK_START_Y - row * BRICK_HEIGHT
            color = BRICK_COLORS[row % len(BRICK_COLORS)]
            brick = Brick(x, y, color)
            bricks.append(brick)
    return bricks


def reset_bricks(bricks):
    for row in range(BRICK_ROWS):
        for col in range(BRICK_COLS):
            x = -350 + col * BRICK_WIDTH
            y = BRICK_START_Y - row * BRICK_HEIGHT
            idx = row * BRICK_COLS + col
            bricks[idx].reset(x, y)


def main():
    try:
        wn = turtle.Screen()
        wn.title("Breakout Game")
        wn.bgcolor("black")
        wn.setup(width=WIDTH, height=HEIGHT)
        wn.tracer(0)

        running = True

        paddle = Paddle()
        ball = Ball()
        game = Game(WIDTH, HEIGHT)
        bricks = create_bricks()

        def paddle_left():
            if not game.game_over and not game.game_paused:
                paddle.move_left(WIDTH)

        def paddle_right():
            if not game.game_over and not game.game_paused:
                paddle.move_right(WIDTH)

        def update_ball_speed():
            speed_multiplier = 1 + (game.level - 1) * 0.2
            ball.set_speed_multiplier(speed_multiplier)

        def restart_game():
            game.reset()
            ball.reset()
            reset_bricks(bricks)

        def handle_key():
            if game.game_paused:
                update_ball_speed()
                game.resume()

        def on_close():
            nonlocal running
            running = False
            try:
                wn.bye()
            except:
                pass

        canvas = wn.getcanvas()
        root = canvas.winfo_toplevel()
        root.protocol("WM_DELETE_WINDOW", on_close)

        wn.listen()
        wn.onkeypress(paddle_left, "Left")
        wn.onkeypress(paddle_right, "Right")
        wn.onkeypress(restart_game, "r")
        wn.onkeypress(restart_game, "R")
        wn.onkeypress(handle_key, "space")
        wn.onkeypress(handle_key, "Return")

        def game_loop():
            nonlocal running
            if not running:
                return

            try:
                if not game.game_over and not game.game_paused:
                    ball.move()
                    ball.check_wall_collision(WIDTH, HEIGHT)
                    ball.check_paddle_collision(paddle)
                    ball.check_brick_collision(bricks, game)

                    if ball.ycor() < -300:
                        ball.reset()
                        game.lose_life()

                    if game.check_win(bricks):
                        game.next_level()
                        ball.reset()
                        reset_bricks(bricks)

                wn.update()
                wn.ontimer(game_loop, GAME_SPEED)
            except tk.TclError:
                running = False

        game_loop()
        wn.mainloop()

    except Exception as e:
        print(f"Game ended: {e}")


if __name__ == "__main__":
    main()
