from tkinter import *
from datetime import date
window = Tk()
window.title("Age calculator app")
window.geometry("400x400")
frame = Frame(window, height=200, width=360, bg="red")
frame.pack(pady=40)
label1 = Label(frame, text="Enter your name:", width=25)
label2 = Label(frame, text="Enter the year u were born:", width=25)
label3 = Label(frame, text="Enter the month you were born:", width=25)
e1 = Entry(frame)
e2 = Entry(frame)
e3 = Entry(frame)
label1.pack()
e1.pack()
label2.pack()
e2.pack()
label3.pack()
e3.pack()
def display():
    name = e1.get()
    year = int(e2.get())
    month = int(e3.get())
    today = date.today()
    age = today.year - year
    message = "Hello " + name + "! You are " + str(age) + " years old."
    result.config(text=message)
button = Button(frame, text="Calculate Age", command=display)
button.pack(pady=10)
result = Label(frame, text="", bg="red")
result.pack()
window.mainloop()
    
