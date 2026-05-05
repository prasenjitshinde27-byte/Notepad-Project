from tkinter import *

root = Tk()
root.geometry("455x232")
root.title(" ListBox Tutorial")

def add():
    global i
    list.insert(ACTIVE, f"{i}")
    i +=1
i = 0


list = Listbox(root)
list.pack()
list.insert(END, "Items in our list")

Button(root, text="Add item", command=add).pack()

root.mainloop()