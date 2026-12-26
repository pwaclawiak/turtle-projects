import turtle
from math import radians, cos, sin, degrees

def calculate_square_diameter(side):
    return (2 * side**2)**(1/2)

def calculate_hypotenuse(side, angle):  # obliczanie przeciwprostokątnej
    return side / cos(radians(angle))

def square(side_length):
    for _ in range(4):
        turtle.forward(side_length)
        turtle.right(90.0)

def square_tunnel(initial_side_length, angle):
    side_length = initial_side_length
    angle_rad = radians(angle)
    

    while side_length > 20:
        square(side_length)

        turtle.forward(side_length * sin(angle_rad))
        turtle.right(angle)

        side_length *= (1 - sin(angle_rad)) / cos(angle_rad)



if __name__ == "__main__":
    SQUARE_SIDE_LENGTH = 200

    turtle.penup()
    turtle.speed(0)
    turtle.left(90)
    turtle.forward(calculate_square_diameter(SQUARE_SIDE_LENGTH)/2)
    turtle.right(135)
    turtle.pendown()

    turtle.speed(8)
    # turtle.hideturtle()
    
    square_tunnel(initial_side_length=SQUARE_SIDE_LENGTH, angle=8)

    turtle.mainloop()