import tkinter as tk

bgColor = "#0A4E03"
windowWidth = 1000
windowHeight = windowWidth/2

#create the window
app = tk.Tk()
app.title("SNAKE")

app.geometry(str(windowWidth) + "x" + str(int(windowHeight)))
app.resizable(width=False, height=False)
app.configure(background=bgColor)

img = tk.PhotoImage(file='snake_.png')
app.iconphoto(True, img)

app.mainloop()