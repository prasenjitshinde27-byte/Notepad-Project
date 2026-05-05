from tkinter import *

root = Tk()
root.geometry("455x232")
root.title("Scrollbar Tutorial")

#FOR CONNECTING SCROLLBAR TO A WIDGET
#1. widget(yscrollbarcommand = scrollbar.set)
#2. scrollbar.config(command=widget.yview)

scrollbar = Scrollbar(root)
#scrollbar = Scrollbar(root,yscrollbarcommand = scrollbar.set)
scrollbar.pack(side=RIGHT,fill=Y)

list = Listbox(root, yscrollcommand = scrollbar.set)
for i in range(345):
    list.insert(END, f"Item{i}")

list.pack()
scrollbar.config(command=list.yview)
root.mainloop()