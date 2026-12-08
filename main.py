import turtle

x = turtle.Turtle()
x.hideturtle()
x.speed(0)
y = 1000
z = 1
a = 360.0 
for i in range(y):
  x.forward(z)
  x.right(50)
  z+=1

turtle.done()