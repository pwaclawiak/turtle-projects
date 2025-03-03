import turtle as t
from math import cos, radians

SIZE = 30
SMALL_ANGLE = 36
SMALL_ANGLE_REM = 180 - SMALL_ANGLE
BIG_ANGLE = 72
BIG_ANGLE_REM = 180 - BIG_ANGLE

# small_base = (2 * SIZE**2 * (1 - cos(radians(SMALL_ANGLE))))**(1/2)

def small_rhomb():
    color = ["yellow", "yellow"]
    for i in range(2):
        t.fillcolor(color[i])
        t.begin_fill()
        t.forward(SIZE)
        t.right(SMALL_ANGLE_REM)
        t.forward(SIZE)
        t.right(SMALL_ANGLE)
        t.end_fill()

def big_rhomb():
    color = ["lightblue", "lightblue"]
    for i in range(2):
        t.fillcolor(color[i])
        t.begin_fill()
        t.forward(SIZE)
        t.left(BIG_ANGLE)
        t.forward(SIZE)
        t.left(BIG_ANGLE_REM)
        t.end_fill()

def blue_star():
    for _ in range(5):
        big_rhomb()
        t.left(BIG_ANGLE)

def blue_crown():
    small_rhomb()
    for _ in range(3):
        big_rhomb()
        t.left(BIG_ANGLE)
    t.left(SMALL_ANGLE_REM)

def transit_crown_to_crown():
    for _ in range(2):
        t.forward(SIZE)
        t.right(SMALL_ANGLE)

def transit_bstar_to_bcrown():
    t.forward(SIZE)
    t.left(BIG_ANGLE)
    t.forward(SIZE)
    t.left(180 - BIG_ANGLE - SMALL_ANGLE)
    t.forward(SIZE)
    t.left(180)

def crown_topping():
    small_rhomb()
    t.right(SMALL_ANGLE_REM)
    small_rhomb()
    t.left(SMALL_ANGLE_REM)
    t.forward(SIZE)
    t.right(SMALL_ANGLE)
    t.forward(SIZE)
    t.right(SMALL_ANGLE)
    small_rhomb()
    t.left(SMALL_ANGLE_REM)
    small_rhomb()
    t.right(SMALL_ANGLE_REM)

def transit_crown_to_topping():
    t.left(SMALL_ANGLE_REM)
    t.forward(SIZE)
    t.left(BIG_ANGLE)
    t.forward(SIZE)
    t.right(SMALL_ANGLE_REM)
    t.forward(SIZE)
    t.right(SMALL_ANGLE)

def transit_topping_to_topping():
    t.forward(SIZE)
    t.left(SMALL_ANGLE)
    t.forward(SIZE)
    t.right(SMALL_ANGLE)

def transit_crown_to_bstar():
    t.left(BIG_ANGLE)
    t.forward(SIZE)
    t.left(SMALL_ANGLE_REM)
    t.forward(SIZE)
    t.right(BIG_ANGLE)
    t.forward(SIZE)
    t.right(SMALL_ANGLE)

##########============---------- Main ----------============##########

t.speed(0)

t.left(SMALL_ANGLE)
blue_star()
transit_bstar_to_bcrown()
for _ in range(5):
    blue_crown()
    transit_crown_to_crown()
transit_crown_to_topping()
for _ in range(5):
    crown_topping()
    transit_topping_to_topping()

# t.speed(1)

transit_crown_to_bstar()
blue_star()
transit_bstar_to_bcrown()
for _ in range(3):
    blue_crown()
    transit_crown_to_crown()






# t.mainloop()