from tkinter import *
window = Tk()
window.title("Click")
window.geometry("100x100")
def char_handle(event):
    print(event.char)
window.bind("<Key>",char_handle)
def btn_handle(event):
    print("The button was clicked")
btn = Button(text = "Click me!")
btn.bind("<Button-1>",btn_handle)
btn.pack()
window.mainloop()
