import tkinter
import math
main = tkinter.Tk()
canvas = tkinter.Canvas(main, width=400, height=400, bg="white")
canvas.pack()
startx = tkinter.IntVar()
starty = tkinter.IntVar()
degrees = tkinter.IntVar()
tkinter.Label(main, text="Start X:").pack()
tkinter.Entry(main, textvariable=startx).pack()
tkinter.Label(main, text="Start Y:").pack()
tkinter.Entry(main, textvariable=starty).pack()
tkinter.Label(main, text="Degrees:").pack()
tkinter.Entry(main, textvariable=degrees).pack()

def sdf(x, y):
    return math.sqrt((x - 300) ** 2 + (y - 300) ** 2) - 50

def create_ray():
    print("Here")
    #angle = math.radians(degrees.get())
    for angle in range(0, 360):
        angle = math.radians(angle)
        dx = math.cos(angle)
        dy = math.sin(angle)
        x = startx.get()
        y = starty.get()
        distance = sdf(x, y)
        print(distance)
        cap = 100
        while distance > 0 and cap > 0:
            print("Here")
            distance = sdf(x, y)
            #canvas.create_line(x, y, x + dx * 10, y + dy * 10, fill="black")
            x += dx * distance
            y += dy * distance
            cap -= 1
        if cap < 100:
            canvas.create_oval(x - 2, y - 2, x + 2, y + 2, fill="black")

tkinter.Button(main, text="Create Ray", command=create_ray).pack()
tkinter.mainloop()