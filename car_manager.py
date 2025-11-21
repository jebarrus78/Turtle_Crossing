from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager():
    def __init__(self):
        self.all_cars = []
        self.move_distance = STARTING_MOVE_DISTANCE

    def create_car(self):
        if random.randint(1,6) == 1:
            new_car = Turtle("square")
            self.all_cars.append(new_car)
            new_car.color(random.choice(COLORS))
            new_car.penup()
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.goto(290, random.randint(-250, 250))
            new_car.setheading(180)


    def move_cars(self):
        for car in self.all_cars:
            car.forward(self.move_distance)
        for car in self.all_cars:
            if car.xcor() < -320:
                self.all_cars.remove(car)
                car.hideturtle()

    def increase_speed(self):
        self.move_distance += MOVE_INCREMENT
