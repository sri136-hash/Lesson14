import turtle

turtle.Screen().bgcolor("pink")
turtle.Screen().setup(500,500)

polygon=turtle.Turtle()

sides=6
angle=360/sides
length=50

for i in range(sides):
    polygon.forward(length)
    polygon.right(angle)

turtle.done()