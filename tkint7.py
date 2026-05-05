from tkinter import *

root= Tk()
root.geometry("620x420")

def getvals():
    print(f"The Username is {uservalue.get()}")
    print(f"The Passvalue is {passvalue.get()}")


user = Label(root, text="Username")
password = Label(root, text="Password")
user.grid()
password.grid(row=1)

# VARIABLES CLASSES IN TKINTER  #
# BooleanVar, DoubleVar, Intvar, StringVar

uservalue = StringVar()
passvalue = StringVar()

userentry = Entry(root, textvariable = uservalue, relief=GROOVE)
passentry = Entry(root, textvariable = passvalue,relief=GROOVE)

userentry.grid(row=0, column=1)
passentry.grid(row=1,column=1)

Button(text="Submit", command=getvals).grid()

root.mainloop() 
