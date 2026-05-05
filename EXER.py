from tkinter import *
from PIL import ImageTk, Image

def every_100(text):
    final_text = " "
    for i in range(0, len(text)):
        final_text += text[i]
        if i%100==0 and i!=0:
            final_text += "\n"
    return final_text
        

root = Tk()
root.title(" Asian News - Latest Khabre")
root.geometry("900x800")

texts = []
photos = []
for i in range (0, 3):
    with open(f"{i+1}.txt") as f:
        text = f.read()
        texts.append(every_100(text))

    image = Image.open(f"{i+1}.png")
    image = image.resize((255,250))
    photos.append(ImageTk.PhotoImage(image))

f1 = Frame(root, width=800, height=70,)
Label(f1, text="CRICKET SPECIAL NEWS", font='lucida 22 bold').pack()
Label(f1, text="July 13, 2026", font='lucida 15').pack()
f1.pack()

p1 = Frame(root, width=900, height=200)
Label(p1,text=texts[0],padx=22,pady=23).pack(side="left")
Label(p1, image=photos[0], anchor="e").pack()
p1.pack(anchor="w")


p2 = Frame(root, width=900, height=200)
Label(p2,text=texts[1],padx=22,pady=23).pack(side="right")
Label(p2, image=photos[1], anchor="e").pack()
p2.pack(anchor="w")


p3 = Frame(root, width=900, height=200,pady=12,padx=15)
Label(p3,text=texts[2],padx=22,pady=23).pack(side="left")
Label(p3, image=photos[2], anchor="e").pack()
p3.pack(anchor="w")


root.mainloop() 