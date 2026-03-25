from tkinter import *
window = Tk()
window.title("Converter app")
window.geometry("400x500")
lbl = Label(text = "Enter a value in cm: ")
lbl.pack()
e1 = Entry()
e1.pack()
def display():
    value = float(e1.get())
    m = value/100
    mm = value*10
    km = value/100000
    print("Meters:",m,"\nMillimeters:",mm,"\nKilometers:",km)
btn = Button(text = "Enter",command = display)
btn.pack()
window.mainloop()