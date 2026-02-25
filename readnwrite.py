from tkinter import *
from tkinter.ttk import * 
from time import strftime

root = Tk()

def letswrite():
	with open("demofile.txt", "w") as f:
		f.write("this is what will be inside the file!")
def letsread():
	with open("demofile.txt", "r") as f:
		content = f.read()
		print(content)


T = Text(root, height = 15, width = 50)
button_write = Button(root, text="Write to FIle", command=letswrite)
button_read = Button(root, text="Read From File", command=letsread)


T.pack()
button_write.pack()
button_read.pack()
root.mainloop()