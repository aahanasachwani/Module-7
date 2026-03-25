from tkinter import *
from datetime import date
window = Tk()
window.title("Widget")
window.geometry("400x500")
lbl = Label(text = "Hey there!",width = 400, fg = "white", bg = "black")
namelbl = Label(text = "Enter your name",width = 200,fg = "white", bg = "black")
text = Entry()
def display():
    global message
    message = "Welcome to my application \ncTodays date is "
    message2 = "Hello "+text.get()+"\n"
    textbox.insert(END,message2)
    textbox.insert(END,message)
    textbox.insert(END,date.today())

textbox = Text(height = 3)
btn = Button(text = "Enter",width = 100, height = 1, fg = "white", bg = "black", command = display)
lbl.pack()
namelbl.pack()
text.pack()
btn.pack()
textbox.pack()

window.mainloop()
