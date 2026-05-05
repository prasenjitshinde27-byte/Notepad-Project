from tkinter import *
root = Tk()
root.geometry("655x455")

root.title(" NEWS PAPER")

paper = Label(text="TIMES OF INDIA", font="calibri")
paper.pack()

data = Label(text='''📰 THE DAILY TIMES

📅 April 30, 2026 | 📍 Bhopal Edition | 💰 ₹5

🗞️ CITY FACES HEAVY RAINFALL, TRAFFIC DISRUPTED

Sudden weather change affects daily life in several areas

By Staff Reporter

\n Bhopal witnessed heavy rainfall on Thursday morning, causing traffic jams and waterlogging in many parts of the city.
\n  Office-goers and students faced difficulties due to delayed transportation.

\n According to local authorities, the rain started early in the morning and continued for several hours.\
\n Areas like MP Nagar and New Market were the most affected.

Officials have advised citizens to avoid unnecessary travel and follow safety guidelines.

🌍 NATIONAL NEWS: GOVERNMENT ANNOUNCES NEW EDUCATION POLICY UPDATE

The government has introduced new changes to the education system, 
focusing on skill-based learning and digital education. 
Experts believe this will help students become more industry-ready.

🌐 INTERNATIONAL NEWS: GLOBAL SUMMIT ON CLIMATE CHANGE

World leaders gathered to discuss climate change and environmental protection. 
Several countries pledged to reduce carbon emissions by 2030.

⚽ SPORTS: INDIA WINS T20 SERIES

The Indian cricket team secured a thrilling victory in the final match,
winning the T20 series 3-2. Fans celebrated across the country.
''', font="Georgia, 12 bold",relief=SUNKEN, padx=12, pady=13)

data.pack(anchor="nw")
root.mainloop() 