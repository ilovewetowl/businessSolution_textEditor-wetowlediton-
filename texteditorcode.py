from tkinter import *
from tkinter.ttk import * 
from time import strftime
root = Tk()

#sets size of main window
root.geometry("512x384")
 
#creates menubar on top of screen
menubar = Menu(root)
def Savefile():
	with open("newfile.txt", "w") as f:
		f.write(Tbox.get("1.0", END))

def openFile():
	with open("newfile.txt", "r") as f:
		content = f.read()
		print(content)
		Tbox.insert("1.0", content)
		

def Openwindow():
	new_window = Toplevel(root)
	new_window.title("Open File")

	entry = Entry(new_window)
	openButton=Button(new_window, text="Open Button", command=openFile)
	
	entry.pack()
	openButton.pack()




#file button
file = Menu(menubar, tearoff = 0)
menubar.add_cascade(label ='File', menu = file)
file.add_command(label ='New File', command = None)
file.add_command(label ='Open...', command = Openwindow)
file.add_command(label ='Save', command = Savefile)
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