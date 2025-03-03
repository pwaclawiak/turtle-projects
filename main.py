import tkinter as tk
import turtle as t

def rectangle(length):
    for _ in range(4):
        t.forward(length)
        t.right(90)

def right_triangle(length):
    for _ in range(3):
        t.forward(length)
        t.right(120)


if __name__ == "__main__":
    t.speed(0)

    # rect_size = 200
    # for i in range(30):
    #     rectangle(rect_size)
    #     t.right(360/30)
    #     rect_size -= 5


    a = 100
    t.width(3)

    t.fillcolor("red")
    t.begin_fill()
    right_triangle(a)
    t.end_fill()

    t.fillcolor("brown")
    t.left(60)
    for _ in range(3):
        t.begin_fill()
        t.forward(a)
        t.right(120)
        t.forward(a)
        t.end_fill()
    
    t.left(90)
    t.forward(a/2)
    


    


    t.mainloop()