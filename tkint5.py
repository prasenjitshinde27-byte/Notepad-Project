from tkinter import *
root = Tk()
root.geometry("655x335")

f1 = Frame(root, bg="black",borderwidth=8, relief=SUNKEN)
f1.pack(side=LEFT,fill="y")


f2 = Frame(root, bg="grey",borderwidth=8, relief=SUNKEN)
f2.pack(side=TOP,fill="x")

 
L1 = Label(f1, text="Project Tkinter- Pycharm")
L1.pack(pady=135)

L2 = Label(f2, text="Welcome to tkinter tutorial", font="Georgia 15 bold", bg="light blue")
L2.pack(pady=10)

root.mainloop()


