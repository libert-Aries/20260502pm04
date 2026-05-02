import turtle
import os


class Game:
    def __init__(self, width=800, height=600):
        self.width = width
        self.height = height
        self.score = 0
        self.lives = 3
        self.high_score = self.load_high_score()
        self.game_over = False
        self.game_paused = False
        self.level = 1

        self.score_display = turtle.Turtle()
        self.score_display.speed(0)
        self.score_display.color("white")
        self.score_display.penup()
        self.score_display.hideturtle()
        self.score_display.goto(0, height / 2 - 40)

        self.message_display = turtle.Turtle()
        self.message_display.speed(0)
        self.message_display.color("white")
        self.message_display.penup()
        self.message_display.hideturtle()
        self.message_display.goto(0, 0)

        self.update_display()

    def load_high_score(self):
        if os.path.exists("high_score.txt"):
            try:
                with open("high_score.txt", "r") as f:
                    return int(f.read())
            except:
                return 0
        return 0

    def save_high_score(self):
        try:
            with open("high_score.txt", "w") as f:
                f.write(str(self.high_score))
        except:
            pass

    def update_score(self, points):
        self.score += points
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
        self.update_display()

    def lose_life(self):
        self.lives -= 1
        self.update_display()
        if self.lives <= 0:
            self.game_over = True
            self.show_message("GAME OVER! Press R to restart")

    def update_display(self):
        self.score_display.clear()
        self.score_display.write(
            f"Score: {self.score}  Lives: {self.lives}  High Score: {self.high_score}  Level: {self.level}",
            align="center",
            font=("Courier", 18, "normal")
        )

    def show_message(self, message):
        self.message_display.clear()
        self.message_display.write(
            message,
            align="center",
            font=("Courier", 24, "bold")
        )

    def clear_message(self):
        self.message_display.clear()

    def reset(self):
        self.score = 0
        self.lives = 3
        self.level = 1
        self.game_over = False
        self.game_paused = False
        self.clear_message()
        self.update_display()

    def check_win(self, bricks):
        for brick in bricks:
            if brick.is_visible():
                return False
        return True

    def next_level(self):
        self.level += 1
        self.show_message(f"Level {self.level}! Press SPACE or ENTER to continue")
        self.game_paused = True

    def resume(self):
        self.game_paused = False
        self.clear_message()
