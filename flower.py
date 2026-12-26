import time
import turtle
import random
import colorsys


def petal(radius:float, fill_color, border_color):
    turtle.fillcolor(fill_color)
    turtle.pencolor(border_color)
    # turtle.color("#282727")
    turtle.begin_fill()
    turtle.circle(radius, 90)
    turtle.left(90)
    turtle.circle(radius, 90)
    turtle.left(90)
    turtle.end_fill()

turtle.Screen().setup(0.7, 0.85)
turtle.bgcolor("#1E1E1E")
turtle.hideturtle()
turtle.tracer(2)
turtle.speed(0)


FILL_COLORS = [
    "#166311",
    "#369C2F",
    "#56265B",
    "#770967",
    "#89071F",
    "#B8182E",
    "#FC1D3A",
    "#EF9E11",
    "#FFDA07",
    "#FF5555",
]

COLORS = [
    "#26A51D",
    "#3FDF33",
    "#90269B",
    "#CF05B1",
    "#EF0E37",
    "#E01D37",
    "#961022",
    "#FF6F08",
    "#FFAE00",
    "#FF1C1C",
]
assert(len(COLORS) == len(FILL_COLORS))
LAYERS = len(COLORS)

while True:
    turtle.width(1)
    turtle.clear()
    turtle.penup()
    turtle.goto(0,0)
    turtle.pendown()
    
    petal_count = 12
    petal_size = 180
    
    for layer_id in range(LAYERS):
        base_angle = 360 / petal_count
        petal_size = petal_size * 0.85
        fill_color = FILL_COLORS[layer_id]
        border_color = COLORS[layer_id]
        variability = 0.33 * (1 - (layer_id / (LAYERS-1)))
        
        turns = [random.randint(int(base_angle*(1 - variability)), int(base_angle*(1 + variability))) for _ in range(petal_count-1)]
        headings = [turtle.heading()%360]
        for turn in turns:
            headings.append((headings[-1] + turn)%360)
        random.shuffle(headings)
        if petal_count == 5:
            print(headings)
        
        for petal_id in range(petal_count):
            turtle.setheading(headings[petal_id])
            petal(petal_size, fill_color, border_color)
        
        petal_count = max(petal_count-1, 5)
        turtle.left(random.randint(1,int(base_angle-1)))
    
    time.sleep(3)

turtle.mainloop()