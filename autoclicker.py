from tkinter import *
import tkinter.ttk
from getlock import GetLocation
from check import Check


fileOpen = open('bool', 'w')
fileOpen.write('False')
fileOpen.close()

w = Tk()
w.title('Auto Clicker')
w.geometry("1000x500")
w.configure(bg="black")
w.iconbitmap(r'Images\autoclicker.ico')


xLabel = Label(text="X = ",bg="black",fg="white",font=("Arial",20))
xLabel.place(relx=0.08,rely=0.3,anchor='w')
xEntry = Entry(font=("Arial",15),width=7)
xEntry.place(relx=0.15,rely=0.3,anchor='w')

yLabel = Label(text="Y = ",bg="black",fg="white",font=("Arial",20))
yLabel.place(relx=0.08,rely=0.5,anchor='w')
yEntry = Entry(font=("Arial",15),width=7)
yEntry.place(relx=0.15,rely=0.5,anchor='w')

getMouseLoc = Button(text="Get mouse location",
                     bg="black",fg="lime",font=("Arial",15),
                     activebackground='grey',activeforeground='lime',
                     command=lambda: GetLocation(w))

getMouseLoc.place(relx=0.9,rely=0.4,anchor='e')

interval_Label = Label(text="Interval (second)",bg="black",fg="white",font=("Arial",20))
interval_Label.place(relx=0.08,rely=0.7,anchor='w')
interval_Entry = Entry(font=("Arial",15),width=10)
interval_Entry.place(relx=0.33,rely=0.705,anchor='w')

countList = ['10','100','1000','endless']

Count_Label = Label(text="Count",bg="black",fg="white",font=("Arial",20))
Count_Label.place(relx=0.08,rely=0.8,anchor='w')
Count_Entry = tkinter.ttk.Combobox(font=("Arial",15),width=10,values=countList)
Count_Entry.place(relx=0.33,rely=0.805,anchor='w')

start_Button = Button(text="Start",
                     bg="lime",fg="black",font=("Arial",20),
                     activebackground='white',activeforeground='lime',
                     command=lambda: Check(w,xEntry.get(),yEntry.get(),interval_Entry.get(),Count_Entry.get()))
start_Button.place(relx=0.8,rely=0.7,anchor='ne')

w.mainloop()