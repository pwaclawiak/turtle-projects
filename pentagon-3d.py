import turtle as t

t.speed(0)

def tight_pentagon(size:float):
    # Left arm
    t.forward(size * 11/12)
    t.right(78)
    
    # Shorter
    t.forward(size * 11/12)
    t.right(72)
    
    # Back
    t.forward(size)
    t.right(72)
    
    # Shorter
    t.forward(size * 11/12)
    t.right(78)
    
    # Right arm
    t.forward(size * 11/12)
    t.right(72)


t.right(90)
t.pensize(2)
t.pencolor("lightgrey")
for _ in range(3):
    tight_pentagon(100)
    t.right(108)

t.right(60)
t.pensize(2)
t.pencolor("black")
for _ in range(3):
    tight_pentagon(100)
    t.right(108)



t.mainloop()