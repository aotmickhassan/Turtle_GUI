import random
import turtle as t

tim = t.Turtle()
t.colormode(255)
tim.speed('fastest')

screen = t.Screen()
# screen.bgcolor("lightblue")

def random_color():
    r=random.randint(0,255)
    g=random.randint(0,255)
    b=random.randint(0,255)
    color=(r,g,b)
    return color

def draw_circle(size_gap):
    for _ in range(int(360/size_gap)):
        tim.color(random_color())
        tim.circle(100)
        tim.setheading(tim.heading()+size_gap)

draw_circle(5)

screen.exitonclick()
