import turtle
import random

# Ekran
ekran = turtle.Screen()
ekran.title("Meteorlardan Kac")
ekran.bgcolor("black")
ekran.setup(width=800, height=600)

# Oyuncu
oyuncu = turtle.Turtle()
oyuncu.shape("square")
oyuncu.color("cyan")
oyuncu.shapesize(stretch_wid=1, stretch_len=3)
oyuncu.penup()
oyuncu.goto(0, -250)

# Skor yazisi
skor = 0
oyun_bitti = False

yazi = turtle.Turtle()
yazi.hideturtle()
yazi.color("white")
yazi.penup()
yazi.goto(-380, 260)
yazi.write("Skor: 0", font=("Arial", 18, "bold"))

# Game over yazisi
mesaj = turtle.Turtle()
mesaj.hideturtle()
mesaj.color("red")
mesaj.penup()

# Meteorlari olustur
meteors = []

for i in range(6):
    meteor = turtle.Turtle()
    meteor.shape("circle")
    meteor.color("orange")
    meteor.penup()
    meteor.speed(0)
    x = random.randint(-370, 370)
    y = random.randint(100, 600)
    meteor.goto(x, y)
    meteors.append(meteor)


def sola_git():
    if oyun_bitti == False:
        x = oyuncu.xcor()
        x = x - 30
        if x < -360:
            x = -360
        oyuncu.setx(x)

def saga_git():
    if oyun_bitti == False:
        x = oyuncu.xcor()
        x = x + 30
        if x > 360:
            x = 360
        oyuncu.setx(x)


ekran.listen()
ekran.onkeypress(sola_git, "Left")
ekran.onkeypress(saga_git, "Right")

# Carpismayi kontrol et
def carpisti_mi(a, b):
    if a.distance(b) < 25:
        return True
    else:
        return False

# Ana oyun
def oyun():
    global skor, oyun_bitti
    if oyun_bitti:
        return
    for meteor in meteors:
        # Meteoru asagi indir
        yeni_y = meteor.ycor() - random.randint(8, 15)
        meteor.sety(yeni_y)

        # Asagi inerse tekrar yukari cik
        if meteor.ycor() < -300:
            meteor.goto(random.randint(-370, 370), random.randint(250, 600))
            skor = skor + 1
            yazi.clear()
            yazi.write("Skor: " + str(skor), font=("Arial", 18, "bold"))
        # Carpistiysa oyun bitsin
        if carpisti_mi(oyuncu, meteor):
            oyun_bitti = True
            mesaj.goto(0, 0)
            mesaj.write("OYUN BITTI", align="center", font=("Arial", 28, "bold"))
            mesaj.goto(0, -40)
            mesaj.write("Skor: " + str(skor), align="center", font=("Arial", 20, "bold"))
            return
    ekran.ontimer(oyun, 50)
# Oyunu baslat
oyun()
ekran.mainloop()