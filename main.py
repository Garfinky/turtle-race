from turtle import Turtle, Screen
import random

is_race_on = False
screen = Screen()
screen.setup(width= 500, height= 400)
user_bet = screen.textinput(title="Who will win?", prompt="Which turtle will win the race? Enter a colour:")
colours = ["red", "orange", "yellow", "green", "blue", "purple"]

turtles = []

ref = Turtle()
ref.hideturtle()
ref.penup()
ref.goto(0, 0)

for i, colour in enumerate(colours):
    t = Turtle(shape= "turtle")
    t.color(colour)
    t.penup()
    t.goto(x= -230, y= -120 + i*50)
    turtles.append(t)

if user_bet:
    is_race_on = True

while is_race_on:

    for turtle in turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winning_colour = turtle.pencolor()
            if winning_colour == user_bet:
                ref.write(f"You win, {winning_colour} won the race!", align="center", font=("Arial", 18, "bold"))
            else:
                ref.write(f"You lose, {winning_colour} won the race!", align="center", font=("Arial", 18, "bold"))
        random_distance = random.randint(0,10)
        turtle.forward(random_distance)


screen.exitonclick()