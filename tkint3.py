from tkinter import * 
from PIL import Image, ImageTk

root = Tk()
  
root.geometry("600x350")

img =Image.open("default.jpg")
photo = ImageTk.PhotoImage(img)

jit_label = Label (image=photo)
jit_label.pack() 


Nikhil = Label (text=" Hi, I am Prasenjit Shinde. I am learning Tkinter. ") 
Nikhil.pack()

root.mainloop() 

