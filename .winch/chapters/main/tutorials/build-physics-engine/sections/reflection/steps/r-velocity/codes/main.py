import tkinter
width = 1000
height = 500
x = 20.0
y = 230.0
vx = 1.5
vy = -5.0
g = 0.01
radius = 10
window = tkinter.Tk()
window.geometry("1020x520")
window.title("physical engine")
canvas = tkinter.Canvas(window, width = width, height = height, bg = "black")
canvas.place(x = 10, y = 10)
def move():
    global x, y, vy
    canvas.delete("ball")
    if x - radius > 0 and x + radius < width and y - radius > 0 and y + radius < height:
        vy += g
        x += vx
        y += vy
    else:
        return
    canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill = "white", tags = "ball")
    window.after(10, move)
canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill = "white", tags = "ball")
move()
window.mainloop()
