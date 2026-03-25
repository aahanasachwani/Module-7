from tkinter import *
from tkinter import messagebox
window = Tk()
window.title("Virus")
window.geometry("200x300")
def display():
    messagebox.showwarning("Alert","You have a virus!")
btn = Button(text = "Click me!",command = display)
btn.pack()
window.mainloop()