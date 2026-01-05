from tkinter import *
from tkinter.ttk import * 
from time import strftime
root = Tk()

#sets size of main window
root.geometry("512x384")
 
#creates menubar on top of screen
menubar = Menu(root)

#file button
file = Menu(menubar, tearoff = 0)
menubar.add_cascade(label ='File', menu = file)
file.add_command(label ='New File', command = None)
file.add_command(label ='Open...', command = None)
file.add_command(label ='Save', command = None)
file.add_separator()
file.add_command(label ='Exit', command = root.destroy)

#edit button
edit = Menu(menubar, tearoff = 0)
menubar.add_cascade(label ='Edit', menu = edit)
edit.add_command(label = 'Color', command = None)
edit.add_command(label = 'Create List', command = None)



#main text box
Tbox = Text(root, height = 500, width = 365)

Tbox.pack()
root.config(menu = menubar)
mainloop()