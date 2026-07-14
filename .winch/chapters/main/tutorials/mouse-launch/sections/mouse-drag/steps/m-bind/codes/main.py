import tkinter
width = 1000
height = 500
x = None
y = None
vx = None
vy = None
g = 0.1
radius = 10
window = tkinter.Tk()
window.geometry("1020x520")
window.title("physical engine")
canvas = tkinter.Canvas(window, width = width, height = height, bg = "black")
canvas.place(x = 10, y = 10)
def move():
    global x, y, vx, vy
    canvas.delete("ball")
    if x - radius <= 0:
        vx = abs(vx) * 0.9
    if x + radius >= width:
        vx = -abs(vx) * 0.9
    if y - radius <= 0:
        vy = abs(vy) * 0.9
    if y + radius >= height:
        vy = -abs(vy) * 0.9
    vy += g
    x += vx
    y = min(y + vy, height - radius)
    canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill = "white", tags = "ball")
    window.after(10, move)
def clicked(event):
    global x, y
    x = event.x
    y = event.y
    canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill = "gray13", tags = "ball")
def released(event):
    global x, y, vx, vy
    vx = (x - event.x) / 10.0
    vy = (y - event.y) / 10.0
    canvas.unbind("<ButtonPress-1>")
    canvas.unbind("<ButtonRelease-1>")
    move()
canvas.bind("<ButtonPress-1>", clicked)
canvas.bind("<ButtonRelease-1>", released)
window.mainloop()
