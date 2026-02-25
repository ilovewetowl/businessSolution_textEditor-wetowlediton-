from tkinter import *
from tkinter.ttk import * 
from time import strftime
import random 

root = Tk()
root.geometry("300x150")

def changeTitle():
	label_3.config(text = 'changed')
def changeLabel():
	label_1.config(text = "changed")
def changeLabel1():
	label_2.config(text = "changed")
def changeRand():
	textlist = random.randint(1, 6)
	if textlist == 6:
		label_1.config(text="rand picked")
	if textlist == 5:
		label_2.config(text="rand picked")
	if textlist == 4:
		label_3.config(text="rand picked")
	if textlist == 3:
		button_1.config(text = "rand picked")
	if textlist == 2:
		button_2.config(text = "rand picked")
	if textlist == 1:
		button_3.config(text = "rand picked")

	

button_1 = Button(root, text="Button 1", command=changeTitle)

button_2 = Button(root, text="Button 2", command=changeLabel)

button_3 = Button(root, text="Button 3", command=changeLabel1)

random_button = Button(root, text="Random button", command=changeRand)

label_1 = Label(root, text="label 1")
label_2 = Label(root, text="label 2")
label_3 = Label(root, text="label 3")

label_1.pack()
label_2.pack()
label_3.pack()
button_1.pack()
button_2.pack()
button_3.pack()

random_button.pack()
root.mainloop()