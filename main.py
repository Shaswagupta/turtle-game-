import random
from turtle import Turtle , Screen
import random as choice

screen = Screen()
screen.setup(600, 600)
user_bet = screen.textinput("make your bet " , "which will win the race ? Enter your colour ")
color = ["red", "green", "yellow", "blue", "black", "pink"]
all_turtle = []

y_positon = [-70, -40, -10, 20, 50, 80]

for i in range (0,5):
    new_turtle = Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.color(color[i])
    new_turtle.goto(-280, y_positon[i])
    all_turtle.append(new_turtle)


if user_bet:
    is_move_on  = True
while is_move_on:

    for turtle in all_turtle:
        if turtle.xcor()> 280 :
            is_move_on = False
            winner_colour = turtle.pencolor()
            if winner_colour == user_bet :
                print (f"you won the mach and the winner of this mach is {winner_colour}")
            else :
                print (f"you lost the match and the winner is {winner_colour}")



        random_distance = random.randint(0,10)
        turtle.forward(random_distance)


screen.exitonclick()