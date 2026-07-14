
from turtle import Turtle,Screen
import random

class Car:
    def __init__(self):
        self.all_cars=[]
        self.move_increment = 10
    def create_car(self):
        random_num=random.randint(1,6)
        if random_num==1:
            new_car=Turtle()
            new_car.penup()
            new_car.color(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            new_car.shape("square")
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.goto(300 , random.randint(-250, 250))
            self.all_cars.append(new_car)
    def move_car(self):
        for car in self.all_cars:
            car.backward(self.move_increment)

    def update_speed(self):
        self.move_increment +=2