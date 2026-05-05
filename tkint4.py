from tkinter import *
root = Tk()
root.geometry("600x350")
root.title("My First GUI")

#  IMPORTANT LABEL OPEARTION #
#text - adds the text
#bg - background
#fg - foreground
#font - sets the font
#padx - x padding
#pady - y padding
#relief - border styling  - SUNKEN , RAISED , GROOVE , RIDGE


# IMPORTANT PACK OPTION #
# anchor =nw = 
#side = top, bottom, left, right
# fill = X & Y
# padx
# pady  

title_label = Label(text =  '''
Guwahati (Assamese: [ɡua.ɦa.ti]), formerly known as Gauhati, 
\nis the largest city of the Indian state of Assam,
\n and also the largest metropolis in northeastern India. Dispur, the capital of Assam,
\n is in the circuit city region located within Guwahati and is the seat of the Government of Assam.  
\n The Lokpriya Gopinath Bordoloi International Airport is the 10th busiest in India, "
\n and the busiest in the Assam and North-East of the country.
\n A major riverine port city along with hills, and one of the fastest growing cities in India,
\n Guwahati is situated on the south bank of the Brahmaputra. 
\n The city is known as the "gateway to North East India"" ,''' , bg="light blue", font="Georgia 10 bold", padx=23, pady=45 ,
relief=RIDGE)

title_label.pack()

root.mainloop()  

