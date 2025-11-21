import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard



speed = .1

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.listen()
player = Player()
screen.onkeypress(player.go_up, "Up")

car_manager = CarManager()
scoreboard = Scoreboard()


game_is_on = True
while game_is_on:
    time.sleep(speed)
    screen.update()
    car_manager.create_car()
    car_manager.move_cars()
    if player.is_colliding_with_cars(car_manager.all_cars):
        scoreboard.game_over()
        game_is_on = False
    if player.is_at_finish_line():
        player.reset_position()
        car_manager.increase_speed()
        scoreboard.increase_score()
        speed += .1
screen.exitonclick()
