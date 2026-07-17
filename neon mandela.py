import turtle
screen = turtle.Screen()
screen.title("Neon Mandela")

board = turtle.Turtle()
board.speed("fastest")
board.hideturtle()

colors = ["#FF00FF", "#00FFFF", "#FFFF00", "#FF0000", "#00FF00", "#0000FF"]
for i in range(80):
    board.color(colors[i % len(colors)])
    board.width(2)
    board.forward(i * 2)
    board.right(91)    

board.penup()
board.goto(0, -60)
board.setheading(90)
board.pendown()
board.color("gold", "yellow")
board.begin_fill()
for _ in range(5):
    board.forward(130)
    board.right(144)

board.end_fill()


board.penup()
board.goto(-50, -150)
board.pendown()
petal_colors = ["#FF69B4", "#FF1493", "#DB7093", "#C71585", "#8B008B"]
for i in range(36):
    board.color(petal_colors[i % len(petal_colors)])
    petal_colors[(i + 2) % len(petal_colors)]
    board.begin_fill()
    for j in range(4):
        board.forward(55)
        board.right(90)
    board.end_fill()
    board.end_fill()

    turtle.done()