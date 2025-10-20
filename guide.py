from tkinter import *
from tkinter import messagebox
from clicker import Clicker

def Back(frame):
    frame.destroy()

text = "# If you want to stop the process press \nthe 'Ctrl+Alt+Delete' then wait 3 seconds and click ESC"

def Ques(window,x,y,interval,count,button1,button2,Guide_frame):
    button1.destroy()
    button2.destroy()

    question = messagebox.askquestion(title="Auto Clicker", message="Start procees?")
    if question == 'yes':
        window.after(1000,Clicker(window, x, y, interval, count))
    else:
        continue_Button = Button(Guide_frame, text="Continue",
                                 bg="lime", fg="black", font=("Arial", 20),
                                 activebackground='white', activeforeground='lime',
                                 command=lambda: Ques(window, x, y, interval, count, back_Button, continue_Button,Guide_frame))
        continue_Button.place(relx=0.8, rely=0.8, anchor='e')

        back_Button = Button(Guide_frame, text="Back",
                             bg="red", fg="black", font=("Arial", 20),
                             activebackground='white', activeforeground='red',
                             command=lambda: Back(Guide_frame))
        back_Button.place(relx=0.2, rely=0.8, anchor='w')

def Guide(window,x,y,interval,count):

    Guide_frame = Frame(width=1000,height=500,bg='black')
    Guide_frame.place(x=0,y=0)

    guide_Label = Label(Guide_frame,text=text,bg="black",fg="white",font=("Arial",20))
    guide_Label.place(relx=0.5,rely=0.5,anchor='center')

    continue_Button = Button(Guide_frame,text="Continue",
                          bg="lime", fg="black", font=("Arial", 20),
                          activebackground='white', activeforeground='lime',
                          command=lambda: Ques(window,x,y,interval,count,back_Button,continue_Button,Guide_frame))
    continue_Button.place(relx=0.8, rely=0.8, anchor='e')

    back_Button = Button(Guide_frame,text="Back",
                          bg="red", fg="black", font=("Arial", 20),
                          activebackground='white', activeforeground='red',
                          command=lambda: Back(Guide_frame))
    back_Button.place(relx=0.2, rely=0.8, anchor='w')