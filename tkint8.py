from tkinter import *

root = Tk()

def getvals():
    print("Submitting your data")
    print(f" {namevalue.get(),phonevalue.get() ,gendervalue.get(),  telephonevalue.get(), paymentvalue.get(),   foodservicevalue.get()}")

    with open("record.txt", "a") as f:
     f.write(f"{namevalue.get(),  phonevalue.get(), gendervalue.get(),telephonevalue.get(),paymentvalue.get(),foodservicevalue.get()}\n")

root.geometry("600x400")

Label(root, text="WELCOME TO CITY OF TECH", font="comicsansm 12 bold", pady=13).grid(row=0,column=3)

name = Label(root, text="Name")
phone = Label(root, text="Phone")
gender = Label(root, text="Gender")
telephone= Label(root, text="Telephone")
payment = Label(root, text="Payment Mode")

name.grid(row=1,column=2)
phone.grid(row=2,column=2)
gender.grid(row=3,column=2)
telephone.grid(row=4,column=2)
payment.grid(row=5,column=2)

namevalue = StringVar()
phonevalue = StringVar()
gendervalue = StringVar()
telephonevalue = StringVar()
paymentvalue = StringVar()
foodservicevalue = IntVar()

nameentry = Entry(root, textvariable=namevalue)
phoneentry = Entry(root, textvariable=phonevalue)
genderentry = Entry(root, textvariable=gendervalue)
telephoneentry = Entry(root, textvariable=telephonevalue)
paymententry = Entry(root, textvariable=paymentvalue)


nameentry.grid(row=1, column=3)
phoneentry.grid(row=2, column=3)
genderentry.grid(row=3, column=3)
telephoneentry.grid(row=4, column=3)
paymententry.grid(row=5, column=3)

foodservice = Checkbutton(text="Want to prebook your meal? ", variable = foodservicevalue)
foodservice.grid(row=6,column=3)

Button(text="Submit to Thanos", command=getvals).grid(row=7, column=3)
root.mainloop()