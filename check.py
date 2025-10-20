from tkinter import messagebox
from guide import Guide

def Check(window,x,y,interval,count):
    if count == 'endless':
        try:
            x = int(x)
            y = int(y)
            interval = float(interval)

            Guide(window,x,y,interval,count)

        except:
            messagebox.showerror(title='Auto Clicker',message='Please enter correct values')
    else:
        try:
            x = int(x)
            y = int(y)
            interval = float(interval)

            count = int(count)

            Guide(window,x,y,interval,count)
        except:
            messagebox.showerror(title='Auto Clicker', message='Please enter correct values')
