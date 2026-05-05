from tkinter import *
root = Tk()

root.geometry("630x565")
root.title("Redexx")

#def myfunc():
   # print("WELCOME TO THE BEAUTIFUL CITY -> EDINBURGH")

# USE THESE TO CREATE A NON DROPDOWN MENU
#mymenu = Menu(root)
#mymenu.add_command(label="File",command=myfunc)
#mymenu.add_command(label="Exit",command=quit)
#root.config(menu=mymenu)

def mytask():
    print("Your task details")

def saveto():
    print("Your task is saved")

def savetask():
    print("Your task file is save as")

def showfile():
    print("Here is your saved file")

filemenu = Menu(root)

m1 = Menu(filemenu, tearoff=0)
m1.add_command(label="New Task", command=mytask)
m1.add_separator()
m1.add_command(label="Save", command=saveto)
m1.add_command(label="Save As", command=savetask)
m1.add_separator()
m1.add_command(label="Show", command=showfile)

root.config(menu=filemenu)
filemenu.add_cascade(label="Data",menu=m1)


m2 = Menu(filemenu, tearoff=0)
m2.add_command(label="Copy", command=mytask)
m2.add_separator()
m2.add_command(label="Cut", command=saveto)
m2.add_command(label="Paste", command=savetask)
m2.add_separator()
m2.add_command(label="Delete", command=showfile)

root.config(menu=filemenu)
filemenu.add_cascade(label="Exit",menu=m2)


root.mainloop()
