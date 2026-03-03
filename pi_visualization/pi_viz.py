import turtle
from colour import Color


screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("white")
screen.title("Pi Visualization")
turtle.speed(0)
turtle.width(2)

with open("pi.txt", "r") as f:
    pi_digits = f.read().strip()

pi_digits = pi_digits[0] + pi_digits[2:]

def visualize_with_turn():
    for i, digit in enumerate(pi_digits[:5]):
        color = f"#{pi_digits[i-5:]}{pi_digits[:i+1]}"
        angle = int(digit) * 36
        
        color_obj = Color(color)

        color_obj.red *= 1.665
        color_obj.green *= 1.665
        color_obj.blue *= 1.665

        color = color_obj.hex
        
        turtle.color(color)
        turtle.forward(10)
        turtle.left(angle)

    for i, digit in enumerate(pi_digits[5:], start=5):
        color = f"#{pi_digits[i-5:i+1]}"
        angle = int(digit) * 36
        
        color_obj = Color(color)

        color_obj.red *= 1.665
        color_obj.green *= 1.665
        color_obj.blue *= 1.665

        color = color_obj.hex
        
        turtle.color(color)
        turtle.forward(10)
        turtle.left(angle)

def visualize_with_heading():
    for i, digit in enumerate(pi_digits[:5]):
        color = f"#{pi_digits[i-5:]}{pi_digits[:i+1]}"
        angle = int(digit) * 36
        
        color_obj = Color(color)

        color_obj.red *= 1.665
        color_obj.green *= 1.665
        color_obj.blue *= 1.665

        color = color_obj.hex
        
        turtle.color(color)
        turtle.forward(10)
        turtle.setheading(angle)

    for i, digit in enumerate(pi_digits[5:], start=5):
        color = f"#{pi_digits[i-5:i+1]}"
        angle = int(digit) * 36
        
        color_obj = Color(color)

        color_obj.red *= 1.665
        color_obj.green *= 1.665
        color_obj.blue *= 1.665

        color = color_obj.hex
        
        turtle.color(color)
        turtle.forward(10)
        turtle.setheading(angle)

visualize_with_heading()
turtle.mainloop()
