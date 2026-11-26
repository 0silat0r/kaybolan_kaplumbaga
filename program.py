# Kaybolan Kaplumbağa Oyunu
import turtle
import random

turtle_screen = turtle.Screen()
turtle_screen.title("Kaybolan Kaplumbağa")
turtle_screen.bgcolor("lightblue")
turtle_screen.setup(width=600, height=500)

# Kaplumbağa
t = turtle.Turtle()
t.shape("turtle")
t.color("green")
t.penup()
t.speed(0)

# Skor ve süre değişkenleri
skor = 0
sure = 30
oyun_aktif = True

# Skor ve süre göstergesi
yazi = turtle.Turtle()
yazi.hideturtle()
yazi.penup()
yazi.goto(0, 210)

def tablo_guncelle():
    yazi.clear()
    yazi.write(
        f"Skor: {skor}   Sure: {sure}",
        align="center",
        font=("Arial", 16, "bold")
    )

# Kaplumbağayı rastgele konumlandır
def kaplumbaga_kaybol():
    x = random.randint(-250, 250)
    y = random.randint(-180, 180)
    t.goto(x, y)


# Kaplumbağanın sürekli kaçması
def otomatik_kacis():
    if oyun_aktif:
        kaplumbaga_kaybol()
        turtle_screen.ontimer(otomatik_kacis, 700)


# Kaplumbağaya tıklama işlemi
def tikla(x, y):
    global skor

    if oyun_aktif:
        skor += 10
        kaplumbaga_kaybol()
        tablo_guncelle()

# Geri sayım
def zamanlayici():
    global sure, oyun_aktif

    if sure > 0:
        sure -= 1
        tablo_guncelle()
        turtle_screen.ontimer(zamanlayici, 1000)
    else:
        oyun_aktif = False
        t.hideturtle()
        yazi.goto(0, 0)
        yazi.write(
            f"Oyun Bitti! Final Skorun: {skor}",
            align="center",
            font=("Arial", 20, "bold")
        )

# Oyunu başlat
t.onclick(tikla)
kaplumbaga_kaybol()
tablo_guncelle()
zamanlayici()
otomatik_kacis()

turtle.mainloop()
