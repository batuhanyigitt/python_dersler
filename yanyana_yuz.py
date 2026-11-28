import turtle
# ekran
screen = turtle.Screen()
screen.bgcolor("white")
# yüz çizen fonksiyon
def draw_face(x, y):
    # yüz
    face = turtle.Turtle()
    face.hideturtle()
    face.penup()
    face.goto(x, y)
    face.pendown()
    face.color("yellow")
    face.begin_fill()
    face.circle(100)
    face.end_fill()
    # gözler
    eye = turtle.Turtle()
    eye.hideturtle()
    eye.penup()
    eye.color("black")
    eye.goto(x - 35, y + 120)
    eye.pendown()
    eye.begin_fill()
    eye.circle(10)
    eye.end_fill()
    eye.penup()
    eye.goto(x + 35, y + 120)
    eye.pendown()
    eye.begin_fill()
    eye.circle(10)
    eye.end_fill()
    # gülümseme
    smile = turtle.Turtle()
    smile.hideturtle()
    smile.penup()
    smile.goto(x - 50, y + 70)
    smile.setheading(-60)
    smile.pendown()
    smile.circle(50, 120)

# iki yüz çiz
draw_face(-200, 0)   # sol yüz
draw_face(100, 0)    # sağ yüz

turtle.done()