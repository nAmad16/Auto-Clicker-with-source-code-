import pyautogui
import keyboard

# This code is still in the solution stage!!!


def Clicker(window,x,y,interval,count):

        print("# If you want to stop the process press the 'Ctrl+Alt+Delete' then wait 3 seconds and click ESC")
        if count == 'endless':
            running = True

            def stop_program(e):
                global running
                if e.name == 's':
                    print("Program stopped.")
                    running = False

            keyboard.on_press(stop_program)

            while running:
                pyautogui.click(x, y, interval=interval)

            keyboard.unhook_all()

        else:
            running = True

            def stop_program(e):
                global running
                if e.name == 's':
                    print("Program stopped.")
                    running = False

            keyboard.on_press(stop_program)

            while running and count > 0:
                pyautogui.click(x, y, interval=interval)
                count -= 1

            keyboard.unhook_all()



















