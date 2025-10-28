# Importing the libary
from tkinter import *
scr=Tk()
a=600

# Creating the screen
scr.geometry("600x600")
scr.config(background="Blue")
scr.title("Basics Homework")
heading=Label(scr,text="Welcome to Blooket").place(x=a/2,y=a/4)
heading=Label(scr,text="Type in your username and password").place(x=a/2,y=200)
username=Entry(scr).place(x=a/2,y=250)
password=Entry(scr).place(x=a/2,y=300)
a=Button(scr,text="ENTER",bg="Gold",width=10,height=5,fg="Orange",font=("verdana",20)).place(x=a/2,y=450)

# Running the loop
scr.mainloop()
