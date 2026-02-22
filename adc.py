import turtle 

t = turtle.Turtle()

t.speed(2)

# Upward triangle 

t.forward(150)

t.left(120)

t.forward(150)  

t.left(120)

t.forward(150)

#Move to draw inverted triangle 

t.penup()

t.backward(100)

t.left(120)

t.forward(100)

t.right(120)

t.pendown()

#Inverted triangle

t.forward(150)

t.right(120)

t.forward(150)

t.right(120)

t.forward(150)

turtle.done()

