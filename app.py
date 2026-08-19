import tkinter as tk
import snake

#window constants
bg_color = "#000000"
window_width = 1000
window_height = window_width/2

#create the window
app = tk.Tk()
app.title("SNAKE")
app.resizable(width=False, height=False)

#adds a icon to the app
img = tk.PhotoImage(file='snake_.png')
app.iconphoto(True, img)

#create a canvas to generate de objects in with the actual window size and background
canvas = tk.Canvas(app, width=window_width, height=int(window_height), bg=bg_color)
canvas.pack()

#instanciate the new snake (temp)
new_snake = snake.Snake()

x_position = 400
y_position = 500
size = 50
y = x_position+size
x = y_position-size

canvas.create_rectangle(x, x_position, y_position, y, fill="#ffffff") #temp test

app.mainloop()