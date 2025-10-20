from tkinter import *
import pyautogui



def GetLocation(frame):
    fileOpen = open('bool', 'r')
    file = fileOpen.read()
    fileOpen.close()

    if file == 'False':
        def update_mouse_position():
            x, y = pyautogui.position()
            position_var.set(f"Mouse Position: X={x}, Y={y}")
            frame.after(1, update_mouse_position)


        position_var = StringVar()
        position_label = Label(frame,textvariable=position_var, font=("Arial", 20),bg="black",fg="white")
        position_label.place(relx=0.9,rely=0.5,anchor='e')

        update_mouse_position()


        fileOpen = open('bool', 'w')
        fileOpen.write('True')
        fileOpen.close()
    elif file == 'True':

        hidelabel = Label(frame, width=30, font=("Arial", 20), bg="black", fg="black")
        hidelabel.place(relx=0.9, rely=0.5, anchor='e')

        fileOpen = open('bool', 'w')
        fileOpen.write('False')
        fileOpen.close()



