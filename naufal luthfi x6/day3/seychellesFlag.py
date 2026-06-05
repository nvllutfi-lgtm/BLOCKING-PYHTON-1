import turtle
def save_as_jpg(canvas, fileName):
    # sama seperti sebelumnya
    pass

def drawRectangle(ttl, x, y, width, height):
    """
    Draw a rectangle of dimensions width and height,
    with upper-left corner at (x, y)
    """
    ttl.up()
    ttl.goto(x, y)
    ttl.setheading(0)
    ttl.down()

    for i in range(2):
        ttl.forward(width)
        ttl.right(90)
        ttl.forward(height)
        ttl.right(90)

    ttl.up()

def drawTriangle(ttl, x1, y1, x2, y2, x3, y3):
    ttl.penup()
    ttl.goto(x1, y1)
    ttl.pendown()

    ttl.goto(x2, y2)
    ttl.goto(x3, y3)
    ttl.goto(x1, y1)

    ttl.penup()

def fillTriangle(ttl, x1, y1, x2, y2, x3, y3, color):
    # warna diberikan dalam format string HEX
    ttl.fillcolor(color)
    ttl.begin_fill()

    drawTriangle(ttl, x1, y1, x2, y2, x3, y3)

    ttl.end_fill()

# Mengatur ukuran layar (1000 x 1000 pixel)
turtle.setup(1500, 1000, 0, 0)

# Definisi warna bendera Seychelles
myBlue   = "#003882"
myYellow = "#FCD647"
myRed    = "#D12421"
myGreen  = "#007336"
myWhite  = "#FFFFFF"