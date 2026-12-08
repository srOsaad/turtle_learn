import turtle
import random

board = [[0,0,0], [0,0,0], [0,0,0]]
turn = random.choice(['x','o']) 

screen = turtle.Screen()
screen.setup(width=1000, height=1000)
screen.title("Speed type")
screen.setworldcoordinates(-4, -4, 4, 4)
screen.bgcolor("black")
screen.tracer(0)

turtle.hideturtle()

def draw_edge_numbers():
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.up()
    pen.color("gray")
    font = ("Arial", 12, "normal")

    #pen.goto(0,0)
    #pen.write('0,0', font = font)

    # top edge: x values
    for x in range(-3, 5):          # starts at -3 so it doesn't overlap the corner
        if x == 4:
            a = "right"
        else:
            a = "center"
        pen.goto(x, -4)
        pen.write(x, align=a, font=font)

    # left edge: y values
    for y in range(-4, 5):
        pen.goto(-3.95, min(y, 3.75))   # pull the top one down so it isn't cut off
        pen.write(y, align="left", font=font)

def draw_tictactoe():
    turtle.pencolor("white")
    turtle.pensize(15)
    turtle.up()
    turtle.goto(-3,-1)
    turtle.setheading(0)
    turtle.down()
    turtle.forward(6)
    turtle.up()
    turtle.goto(-3, 1)
    turtle.down()
    turtle.forward(6)
    turtle.up()
    turtle.goto(-1, 3)
    turtle.setheading(270)
    turtle.down()
    turtle.forward(6)
    turtle.up()
    turtle.goto(1, 3)
    turtle.down()
    turtle.forward(6)

def CIRCLE(x, y):
    turtle.up()
    turtle.goto(x ,y - 0.75)
    turtle.setheading(0)
    turtle.color("dodger blue")
    turtle.down()
    turtle.circle(0.75, steps=100)

def XX(x, y):
    turtle.color("red")
    turtle.up()
    turtle.goto(x - 0.75, y - 0.75)
    turtle.down()
    turtle.goto(x + 0.75, y + 0.75)
    turtle.up()
    turtle.goto(x - 0.75, y + 0.75)
    turtle.down( )
    turtle.goto(x + 0.75, y - 0.75)

def draw_piece(i, j, p):
    if p == 0:
        return
    x, y = 2 * (j - 1) , -2 * (i - 1)
    if p == 1:
        XX(x,y)
    else:
        CIRCLE(x,y)

def play(x,y):
    print(str(x)+' '+str(y))

draw_edge_numbers()
draw_tictactoe()
CIRCLE(-2,2)
screen.update()
turtle.pencolor("green")
turtle.forward(5)
screen.onclick(play)
screen.mainloop()
