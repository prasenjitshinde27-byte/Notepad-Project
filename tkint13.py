from tkinter import *
from tkinter import messagebox as tmsg

root = Tk()
root.geometry("455x230")
root.title("Slider Tutorial")

def getdollar():
    print(f"Dollar is credited in your accounts {myslider.get()} check it")
    tmsg.showinfo("Amount Credited",f"Dollar is credited in your accounts {myslider.get()} check it")


Label(root, text="How many dollors do you want?").pack()
myslider = Scale(root, from_=0, to=100, orient=HORIZONTAL,tickinterval=50)
myslider.set(5)
myslider.pack()
Button(root, text="Get dollars!",pady=8, command=getdollar).pack()

root.mainloop()