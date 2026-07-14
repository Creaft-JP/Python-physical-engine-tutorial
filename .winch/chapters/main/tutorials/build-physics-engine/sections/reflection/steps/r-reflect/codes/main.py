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
canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill = "white", tags = "ball")
move()
window.mainloop()
