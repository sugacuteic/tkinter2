from tkinter import *
from tkinter.ttk import *
screen = Tk()
screen.geometry("600x600")
screen.config(background= "white", relief = GROOVE, borderwidth = 10)

def go():
    import time
    while progressbar["value"] < 100:
        progressbar["value"] += 10
        time.sleep(0.2)
Label(screen, text = "Basics", foreground = "black", background = "orange").place(x = 300, y = 70)
Entry(screen, background = "blue", foreground = "white", width = 20, font = ("Arial 30 ")).place(x = 200, y = 100)
progressbar = Progressbar(screen, orient = "vertical", length = 200, mode = "indeterminate")
progressbar.pack(padx = 20, side = "right", anchor = "ne")
Spinbox(screen, from_= 0, to= 10).pack()
# Button(screen, text = "Button", borderwidth = 3, relief = "sunken").place(x = 300, y = 300)
Button(screen, text = "button", command = go).pack(side = "bottom")


menubar = Menu(screen, background = "green", relief = "raised")
file = Menu(menubar, tearoff = 0)
menubar.add_cascade(label = "File", menu = file)
file.add_command(label = "New File...", command = None)
file.add_command(label = "Save File", command = None)
file.add_command(label = "Open File...", command = None)
file.add_separator()
file.add_command(label = "Exit", command = screen.destroy)


screen.config(menu = menubar)


screen.mainloop()