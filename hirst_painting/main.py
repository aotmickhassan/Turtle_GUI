import random
import turtle as t

tim = t.Turtle()
t.colormode(255)
tim.speed("fastest")
tim.penup()
tim.hideturtle()

color_list = [(166, 96, 23), (227, 137, 74), (15, 32, 55), (237, 78, 95),
              (45, 106, 147), (222, 212, 3), (144, 178, 207), (211, 150, 161), (132, 216, 206), (239, 94, 37),
              (164, 45, 135),
              (84, 181, 7), (52, 91, 85), (135, 216, 221), (231, 210, 83), (202, 140, 17), (133, 199, 175),
              (209, 185, 178),
              (231, 167, 180), (41, 79, 73), (160, 190, 229), (9, 69, 125), (141, 30, 114), (85, 140, 165),
              (35, 67, 62),
              (121, 104, 2)]

tim.setheading(225)
tim.forward(300)
tim.setheading(0)
number_of_dots = 100

for dot_count in range(1, number_of_dots + 1):
    tim.dot(20, random.choice(color_list))
    tim.forward(50)

    if dot_count % 10 == 0:
        tim.setheading(90)
        tim.forward(50)
        tim.setheading(180)
        tim.forward(500)
        tim.setheading(0)

screen = t.Screen()
screen.exitonclick()
