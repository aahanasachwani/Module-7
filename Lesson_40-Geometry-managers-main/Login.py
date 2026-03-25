from tkinter import *
window = Tk()
window.title("Login app")
window.geometry("400x400")
frame = Frame(window, height = 200,width = 360, bg = "red")
label1 = Label(frame, text = "Enter your name: ",width = 12)
label2 = Label(frame, text = "Enter your age: ",width = 12)
label3 = Label(frame, text = "Enter your password: ",width = 15)
e1 = Entry(frame)
e2 = Entry(frame)
e3 = Entry(frame,show = "*")

def display():
    name = e1.get()
    m1 = "Hello "+name
    m2 = "\nYour account has been created!"
    textbox.insert(END,m1)
    textbox.insert(END,m2)
textbox = Text(bg = "blue",fg= "white")
btn =Button(text = "Create",command = display)
frame.place(x=20,y=0)
label1.place(x=20,y=20)
e1.place(x=150,y=20)
label2.place(x=20,y=80)
e2.place(x=150,y=80)
label3.place(x=20,y=140)
e3.place(x=150,y=140)
btn.place(x=130,y=210)
textbox.place(x=0,y=250)
window.mainloop()

    
