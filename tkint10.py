from tkinter import *

def harry(event):
    print(f" You Clicked on the button at  {event.x} , {event.y}")

root = Tk()
root.title("Events in Tkinter")
root.geometry("644x334")

widget = Button(root, text='Click Me')
widget.pack()

widget.bind('<Button-1>', harry)

root.mainloop()