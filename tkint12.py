from tkinter import *
from tkinter import messagebox as tmsg
root = Tk()

root.geometry("630x565")
root.title("Redexx")

#def myfunc():
   # print("WELCOME TO THE BEAUTIFUL CITY -> EDINBURGH")

def help():
    print("I WILL HELP YOU")
    tmsg.showinfo("Help", "Let's find out the solution")

def rating():
    print("Give us rating and your feedback")
    value = tmsg.askquestion("Is this is helpful", "I hope your problem is solved")
    print(value)
    if value == "yes":
        msg = "Awesome! Go ahead"
    else:
        msg = "Tell me what exactly your problem is...?"
    tmsg.showinfo('Experience', msg)


def divya():
    ans = tmsg.askretrycancel("Divya se dosti kar lo", "Sorry divya aapki friend nahi banegii")
    if ans:
        print("Try karne par bhi kuch nahi hoga")
    else:
        print("Good broo cancel kar diya warna pidte")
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

m3 = Menu(filemenu, tearoff=0)
filemenu.add_cascade(label="Help",menu=m3)
m3.add_command(label="Help", command=help)
m3.add_command(label="Rate Us", command=rating)
m3.add_command(label="Crush Divya", command=divya)
root.config(menu=filemenu)

root.mainloop()
