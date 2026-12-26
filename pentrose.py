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

def outer_circle():
    blue_star()
    transit_bstar_to_bcrown()
    for _ in range(3):
        blue_crown()
        if _ < 2:
            transit_crown_to_crown()

def transit_outer_circle_to_laurel_fill():
    t.forward(SIZE)
    t.left(BIG_ANGLE)
    t.forward(SIZE)
    t.right(180)

def laurel_fill():
    big_rhomb()
    t.left(BIG_ANGLE)
    big_rhomb()

def transit_laurel_fill_to_outer_circle():
    t.forward(SIZE)
    t.left(SMALL_ANGLE)
    t.forward(SIZE)
    t.left(SMALL_ANGLE)
    t.forward(SIZE)
    t.left(SMALL_ANGLE)
    t.forward(SIZE)
    t.left(BIG_ANGLE)
    t.forward(SIZE)
    t.right(SMALL_ANGLE)

def transit_circle_to_double_star():
    t.right(BIG_ANGLE)
    t.forward(SIZE)
    t.right(BIG_ANGLE)
    t.forward(SIZE)
    t.left(SMALL_ANGLE)
    t.forward(SIZE)
    t.left(BIG_ANGLE)
    t.forward(SIZE)
    t.right(SMALL_ANGLE)

def transit_double_star_arm_to_next_arm():
    t.forward(SIZE)
    t.right(SMALL_ANGLE)
    t.forward(SIZE)
    t.left(BIG_ANGLE_REM)

def double_star_arm():
    small_rhomb()
    t.right(SMALL_ANGLE_REM)
    small_rhomb()
    t.left(SMALL_ANGLE_REM)
    big_rhomb()

def transit_double_star_to_blue_star():
    t.forward(SIZE)
    t.right(SMALL_ANGLE)
    t.forward(SIZE)
    t.right(SMALL_ANGLE)
    t.forward(SIZE)
    t.left(SMALL_ANGLE_REM)
    t.forward(SIZE)
    t.right(BIG_ANGLE)
    t.forward(SIZE)
    t.right(SMALL_ANGLE)

def transit_blur_star_to_double_star():
    t.right(BIG_ANGLE)

def double_star():
    for _ in range(5):
        double_star_arm()
        transit_double_star_arm_to_next_arm()


def draw_outer_circles():
    for _ in range(5):
        outer_circle()
        transit_outer_circle_to_laurel_fill()
        laurel_fill()
        transit_laurel_fill_to_outer_circle()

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
draw_outer_circles()

transit_circle_to_double_star()
double_star()
t.speed(1)
transit_double_star_to_blue_star()
blue_star()
transit_circle_to_double_star()
double_star()









t.mainloop()