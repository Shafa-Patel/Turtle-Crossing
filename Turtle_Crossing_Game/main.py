from turtle import Turtle,Screen
from player import Player
from cars import Car
import time
from levels import level
screen = Screen()
screen.colormode(255)
screen.setup(width=600,height=600)
screen.title("Turtle Crossing Game")
screen.tracer(0)
level=level()
cars = Car()

player = Player()
screen.listen()

screen.onkey(player.move, "Up")

is_game_on = True
while is_game_on:
    time.sleep(0.1)
    screen.update()

    cars.create_car()
    cars.move_car()

    for car in cars.all_cars:
        if car.distance(player) <20:
            level.game_over()
            is_game_on = False
    if player.ycor()>250:
        level.level_upgrade()
        player.reset()
        cars.update_speed()

screen.update()



screen.exitonclick()