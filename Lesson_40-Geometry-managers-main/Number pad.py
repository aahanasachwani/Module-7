from tkinter import *
window = Tk()
window.title("Number pad")
window.geometry("250x300")
nums = [[1,2,3],[4,5,6],[7,8,9],["#",0,"*"]]
for i in range(4):
    window.columnconfigure(i,weight = 1, minsize = 75)
    window.rowconfigure(i,weight = 1, minsize = 50)
    for j in range(0,3):
        frame = Frame(master = window, relief = GROOVE, borderwidth= 5)
        frame.grid(row = i, column= j)
        label = Label(master = frame, text =nums[i][j], bg = "white")
        label.pack(padx = 3,pady = 5)
window.mainloop()