import turtle
import random
import math

# pengaturan layar 
screen = turtle.Screen()
screen.setup(800, 700)
screen.title("💜 Purple Love Garden 💜")
screen.bgcolor("#160d2b")
screen.tracer(0)

# membuat bintang
stars = turtle.Turtle()
stars.hideturtle()
stars.speed(0)
stars.penup()

for i in range(90):
    stars.goto(
        random.randint(-380, 380),
        random.randint(-330, 330)
    )
    stars.dot(
        random.randint(2, 5),
        random.choice([
            "#ffffff", "#d8b4fe",
            "#c084fc", "#a855f7"
        ])
    )

# fungsi menggambar hati
def heart_shape(pen, x, y, scale, color):
    points = []

    for i in range(361):
        t = math.radians(i)

        hx = 16 * math.sin(t)**3
        hy = (
            13 * math.cos(t)
            - 5 * math.cos(2*t)
            - 2 * math.cos(3*t)
            - math.cos(4*t)
        )

        points.append((
            x + hx * scale,
            y + hy * scale
        ))

    pen.penup()
    pen.goto(points[0])
    pen.color(color)
    pen.fillcolor(color)
    pen.pendown()
    pen.begin_fill()

    for point in points[1:]:
        pen.goto(point)

    pen.goto(points[0])
    pen.end_fill()
    pen.penup()

# love besar
heart = turtle.Turtle()
heart.hideturtle()
heart.speed(0)

# judul
title = turtle.Turtle()
title.hideturtle()
title.penup()

title.goto(0, 255)
title.color("#f3e8ff")
title.write(
    "WELCOME TO PURPLE LOVE",
    align="center",
    font=("Arial", 23, "bold")
)

title.goto(0, 220)
title.color("#d8b4fe")
title.write(
    "A little garden full of love",
    align="center",
    font=("Arial", 13, "italic")
)

# pesan romantis
message = turtle.Turtle()
message.hideturtle()
message.penup()
message.color("white")

messages = [
    "You are my favorite person 💜",
    "You make my world beautiful ✨",
    "Sending you lots of love!",
    "You deserve all the happiness 💗",
    "Forever in my heart 💜",
    "Keep smiling, beautiful soul!"
]

index = 0

def show_message():
    global index

    message.clear()
    message.goto(0, -195)

    message.write(
        messages[index],
        align="center",
        font=("Arial", 15, "bold")
    )

    index = (index + 1) % len(messages)
    screen.update()

show_message()

# tombol
button = turtle.Turtle()
button.hideturtle()
button.speed(0)

def draw_button(x, y, label):

    button.penup()
    button.goto(x - 95, y - 20)
    button.color("#e9d5ff")
    button.fillcolor("#7e22ce")
    button.pendown()
    button.begin_fill()

    for i in range(2):
        button.forward(190)
        button.left(90)
        button.forward(40)
        button.left(90)

    button.end_fill()
    button.penup()

    button.goto(x, y - 8)
    button.color("white")
    button.write(
        label,
        align="center",
        font=("Arial", 11, "bold")
    )

draw_button(-110, -275, "NEXT MESSAGE")
draw_button(110, -275, "ADD HEART")

# menambahkan love kecil
extra = turtle.Turtle()
extra.hideturtle()
extra.speed(0)

def add_heart():

    x = random.randint(-320, 320)
    y = random.randint(-130, 145)

    scale = random.uniform(0.4, 0.7)

    color = random.choice([
        "#c084fc",
        "#e9d5ff",
        "#a855f7",
        "#f0abfc",
        "#d8b4fe"
    ])

    heart_shape(extra, x, y, scale, color)

    # Memperbarui tampilan
    screen.update()

# fungsi klik tombol
def click(x, y):

    # Tombol NEXT MESSAGE
    if -205 <= x <= -15 and -295 <= y <= -255:
        show_message()

    # Tombol ADD HEART
    elif 15 <= x <= 205 and -295 <= y <= -255:
        add_heart()

screen.onclick(click)

# animasi love berdetak
sizes = [9.5, 9.8, 10.1, 10.3, 10.1, 9.8]

colors = [
    "#a855f7",
    "#b76cf5",
    "#c084fc",
    "#d8b4fe",
    "#c084fc",
    "#b76cf5"
]

frame = 0

def animate():
    global frame

    # Membersihkan hati sebelumnya
    heart.clear()

    # Menggambar hati di tengah layar
    heart_shape(
        heart,
        0,
        30,
        sizes[frame],
        colors[frame]
    )

    frame = (frame + 1) % len(sizes)

    screen.update()
    screen.ontimer(animate, 150)

animate()

# menjalankan program
screen.mainloop()
