from tkinter import *
root = Tk()
root.geometry("635x345")

def hello():
    print("Hello MFs")

frame = Frame(root, borderwidth=5,bg="grey", relief=GROOVE)
frame.pack(side=LEFT, anchor='nw')

b1 = Button(frame, fg="dark blue", text="Print It", command=hello)
b1.pack()

root.mainloop()