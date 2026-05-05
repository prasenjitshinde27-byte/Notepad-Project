from tkinter import *

root = Tk()

canvas_width = 800
canvas_height = 400

root.geometry(f"{canvas_width}x{canvas_height}")
root.title("JITT ART")
root.configure(bg="#1e1e2f")

can_widget = Canvas(root, width=canvas_width, height=canvas_height, bg="#2b2b3c", highlightthickness=0)
can_widget.pack()

center_x = canvas_width // 2

# Rectangle background
can_widget.create_rectangle(50, 50, 750, 350, fill="#393e46", outline="")

# Title
can_widget.create_text(center_x, 90, text="TKINTER TUTORIAL", fill="white", font=("Helvetica", 24, "bold"))

# Circle
can_widget.create_oval(center_x-100, 150, center_x+100, 350, fill="#00adb5", outline="")

root.mainloop()