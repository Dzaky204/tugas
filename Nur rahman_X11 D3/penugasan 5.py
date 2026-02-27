import turtle

t = turtle.Turtle()
t.speed(0)

# gambar bola
t.penup()
t.goto(0, -100)
t.pendown()

t.color("blue")
t.begin_fill()
t.circle(100)   # radius bola
t.end_fill()

turtle.done()