import turtle

# Ekran oluştur
screen = turtle.Screen()
screen.bgcolor("white")

# Kalem oluştur
pen = turtle.Turtle()
pen.speed(3)

# 1 tane üçgen çizen fonksiyon
def ucgen_ciz():
    for i in range(3):
        pen.forward(100)
        pen.left(120)

# 3 tane yan yana çiz
for i in range(3):
    ucgen_ciz()
    pen.penup()       
    pen.forward(150)   
    pen.pendown()      

turtle.done()





import turtle
screen = turtle.Screen()
screen.bgcolor("white")
# Kalem
pen = turtle.Turtle()
pen.speed(3)
# Kare çizen fonksiyon
def kare_ciz():
    for i in range(4):
        pen.forward(100)
        pen.left(90)
# ÜST SOL
kare_ciz()
# ÜST SAĞ
pen.penup()
pen.forward(120)
pen.pendown()
kare_ciz()
# ALT SAĞ
pen.penup()
pen.right(90)
pen.forward(120)
pen.right(90)
pen.pendown()
kare_ciz()
# ALT SOL
pen.penup()
pen.left(90)
pen.forward(120)
pen.left(90)
pen.pendown()
kare_ciz()
turtle.done()