import tkinter
width = 1000
height = 500
x = 20.0
y = 250.0
vx = 1.5
radius = 10
window = tkinter.Tk()
window.geometry("1020x520")
window.title("physical engine")
canvas = tkinter.Canvas(window, width = width, height = height, bg = "black")
canvas.place(x = 10, y = 10)
def move():
    global x
    canvas.delete("ball")
