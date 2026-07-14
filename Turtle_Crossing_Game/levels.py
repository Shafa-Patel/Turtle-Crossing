from turtle import Turtle

class level(Turtle):
    def __init__(self):
        super().__init__()
        self.stage=0
        self.levelup()

    def levelup(self):
        self.penup()
        self.hideturtle()
        self.goto(-270,250)
        self.write(f"Level : {self.stage}",False,"left",("Arial", 20, "normal"))

    def level_upgrade(self):
        self.clear()
        self.color()
        self.stage+=1
        self.levelup()

    def game_over(self):
        self.goto(0, 0)
        self.write(f"Game Over",False,"center",("Arial", 20, "normal"))
