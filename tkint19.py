from tkinter import *

root = Tk()
root.geometry("655x440")
root.title("Codex - Title for GUI")
root.config(bg="grey")

width = root.winfo_screenwidth()
height = root.winfo_screenheight()

print(f"{width}x{height}")
Button(text="Close", command = root.destroy).pack()

root.mainloop()