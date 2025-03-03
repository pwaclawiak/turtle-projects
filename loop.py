import turtle as t
from time import sleep

t.speed(2)
# t.hideturtle()
t.shapesize(0.3, 0.3, 0.3)

def loop_part():
    t.forward(10)
    t.right(60)
    t.forward(100)
    t.right(120)
    t.forward(90)
    t.right(120)
    t.forward(70)
    t.left(60)
    t.forward(10)
    t.left(120)
    t.forward(90)
    t.right(120)

while True:
    for _ in range(3):
        loop_part()
    sleep(1.2)
    t.clear()
    sleep(0.7)

t.mainloop()