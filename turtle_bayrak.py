import turtle

# ekran ayarları
screen = turtle.Screen()
screen.title("Almanya Bayrağı")

# turtle ayarları
t = turtle.Turtle()
t.speed(5)

# dikdörtgen çizme fonksiyonu
def rectangle(color):
    t.color(color)
    t.begin_fill()
    
    for _ in range(2):
        t.forward(300)  # genişlik
        t.right(90)
        t.forward(100)  # yükseklik
        t.right(90)
        
    t.end_fill()

# başlangıç konumu
t.penup()
t.goto(-150, 150)
t.pendown()

# siyah şerit
rectangle("black")

# kırmızı şerit
t.penup()
t.goto(-150, 50)
t.pendown()
rectangle("red")

# sarı şerit
t.penup()
t.goto(-150, -50)
t.pendown()
rectangle("gold")

# bitir
turtle.done()