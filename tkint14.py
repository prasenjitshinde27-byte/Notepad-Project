from tkinter import *
from tkinter import messagebox as tmsg

root = Tk()
root.geometry("455x230")
root.title("RadioButton Tutorial")

def order():
    tmsg.showinfo("Order Received!",f"We have received your order for {var.get()} . Thanks for ordering")
    print("")

var = StringVar()
var.set("Radio")
#var.set(1)
Label(root,text="What would you like to have sir" ,font="georgia 15", justify=LEFT, padx=12).pack()
radio = Radiobutton(root,text="Dosa", padx=14, variable=var, value="Dosa").pack(anchor="w")

radio = Radiobutton(root,text="Idli", padx=14, variable=var, value="Idli").pack(anchor="w")

radio = Radiobutton(root,text="Matcha", padx=14, variable=var, value="Matcha").pack(anchor="w")


Button(text="Get My Order", command=order).pack()


root.mainloop()