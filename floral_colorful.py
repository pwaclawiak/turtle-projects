import turtle as t

blue = "#86DAFF"
violet = "#A685F1"
lt_violet = "#C9B0FD"
yellow = "#FFCD4D"
orange = "#FD8A51"
red = "#F9758E"
green = "#99EF9D"

size = 100

def step(size):
    t.circle(size, 60)

def petal(size:float, color:str=None):
    if color:
        t.fillcolor(color)
        t.begin_fill()
    for _ in range(2):
        step(size)
        t.left(120)
    if color:
        t.end_fill()

def sucked_triangle(size:float, color:str="#000000"):
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(3):
        step(size)
        t.left(180)
    t.end_fill()

def snowflake(size:float, color:str="#000000"):
    t.fillcolor(color)
    t.begin_fill()
    t.circle(size)
    t.end_fill()
    t.right(120)
    step(size)
    t.left(120)
    t.begin_fill()
    for _ in range(6):
        t.circle(size, 180)
        t.left(120)
    t.end_fill()

def hexagon(size:float, color:str="#000000"):
    t.fillcolor(color)
    t.begin_fill()
    # outer edge
    for i in range(6 * 2):
        step(size)
        t.right((1 - i%2) * 60)
    t.left(120)
    t.end_fill()

def hexagon_fill(size:float, color:str="#000000"):
    t.fillcolor(color)
    t.begin_fill()
    # inner edge
    for i in range(6 * 2):
        step(size)
        t.right((1 + i%2) * 60)
    t.end_fill()

def star(size:float, color:str="#000000"):
    t.fillcolor(color)
    t.begin_fill()
    # outer edge
    for _ in range(6):
        for j in range(2):
            step(size)
            t.right((1 - j%2) * 120)
        t.left(60)
    t.end_fill()

def star_fill(size:float, color:str="#000000"):
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(6):
        t.circle(size, 120)
        t.right(180)
    t.end_fill()

def small_hexagon_fill(size:float, color:str="#000000"):
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(6):
        step(size)
        t.right(120)
    t.end_fill()

def flower(size:float, color:str=None):
    for _ in range(6):
        petal(size, color)
        t.left(60)

    


if __name__ == "__main__":
    t.speed(0)
    t.pensize(10)

    # outer circle
    t.circle(size, 180)
    t.fillcolor(blue)
    t.begin_fill()
    t.circle(size*2)
    t.end_fill()

    hexagon(size, red)
    hexagon_fill(size, orange)

    step(size)
    t.left(180)
    star(size, yellow)
    
    t.left(60)
    star_fill(size, green)
    
    step(size)
    t.left(180)
    snowflake(size, blue)
    
    step(size)
    small_hexagon_fill(size, violet)
    
    t.right(60)
    step(size)
    flower(size, lt_violet)



t.mainloop()