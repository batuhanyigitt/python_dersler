import turtle

ekran = turtle.Screen()
ekran.bgcolor("white")

kalem = turtle.Turtle()
kalem.pensize(3)
kalem.color("blue")

# paralelkenar çizen fonksiyon
def paralelkenar():
    for i in range(2):
        kalem.forward(200)
        kalem.left(60)
        kalem.forward(120)
        kalem.left(120)

# ilk paralelkenar
paralelkenar()

# ikinci paralelkenar için kalemi yana taşı
kalem.penup()
kalem.goto(250, 0)  # sağa kaydırma
kalem.pendown()

# ikinci paralelkenar
paralelkenar()

turtle.done()