from turtle import *

def arrow(size: float):
    right(135)
    forward(size)
    backward(size)
    left(90)
    backward(size)
    forward(size)
    left(45)


if __name__ == "__main__":
    speed(5)
    pensize(3)

    small_arrow_size = 25
    big_arrow_size = 50
    radius = diagonal = big_arrow_size*2**(1/2)

    right(90)
    back(diagonal/2)
    arrow(big_arrow_size)

    penup()
    right(180)
    forward(diagonal)
    pendown()

    arrow(big_arrow_size)
    forward(diagonal/2)
    left(90)

    circle(radius, None, 36)



    mainloop()