from tkinter import *
scr=Tk()

scr.geometry("800x800")
scr.config(bg="orange",)
scr.title("menubar")

menubar=Menu(scr)
file=Menu(menubar)
menubar.add_cascade(label="File",menu=file)
file.add_command(label="New File",command=None)
file.add_separator()
file.add_command(label="exit",command=scr.destroy)

scr.config(menu=menubar)
scr.mainloop()